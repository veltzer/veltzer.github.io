#!/usr/bin/env python

"""Compare the pages Google has indexed with the pages the sitemap lists.

Google has no call that returns "every indexed URL of this site". The two
it does have are used together, cheapest first:

1. Search Analytics, one request for the whole site: every page that showed
   up in a search result in the last --days days. A page that was shown is
   indexed, so this settles most of the sitemap at once.
2. URL Inspection, one request per page, for the pages step 1 did not
   settle. This is the verdict the Search Console page shows, and it names
   the reason a page is not indexed. It is the slow half: about seven
   seconds a page, and a quota of 2000 a day. So step 1 runs first, and a
   page inspected and found indexed is remembered in CACHE for --max-age
   days: a first run inspects several hundred pages, later ones only the
   new pages and the ones still waiting. --no-inspect skips the step.

Authentication is the gcloud login, not a key in a file: the token comes
from `gcloud auth application-default print-access-token`, and that login
must carry the Search Console scope. Once:

    gcloud auth application-default login \\
        --scopes=https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/webmasters.readonly
    gcloud services enable searchconsole.googleapis.com --project=veltzer-githubpages-id

The quota project is this repository's own GCP project, the gcp_project named
in .gcp.conf (veltzer-githubpages-id), not whatever quota project the gcloud
login happens to carry, so the site's API use stays out of other projects.

Not part of the build: it talks to the network and reports Google's state,
not the tree's. It always exits 0 when it could ask; a page waiting to be
crawled is not a failure of this repo. See doc/SEO.md.
"""

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import time
import tomllib
import urllib.parse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path
from typing import TYPE_CHECKING, Any

import requests

if TYPE_CHECKING:
    from requests.sessions import Session

CONFIG = tomllib.loads(
    (Path(__file__).resolve().parent.parent / "rssite.toml").read_text(encoding="utf-8")
)
SITE = CONFIG["base_url"].rstrip("/")
# The Search Console property: a domain property, which covers every host
# and every repository that publishes under the domain.
PROPERTY = "sc-domain:" + (urllib.parse.urlparse(SITE).hostname or "")
API = "https://searchconsole.googleapis.com"
# This repository's GCP project: the quota project of every request.
GCP_CONF = Path(__file__).resolve().parent.parent / ".gcp.conf"
TIMEOUT = 60
# Search Analytics returns at most this many rows a request.
PAGE_ROWS = 25000
# Attempts at one request before giving up on it.
RETRIES = 3
# Parallel URL inspections; well inside the 600-a-minute quota.
WORKERS = 8
# Pages an inspection found indexed, with the day it said so. Google's state,
# not the tree's, so it lives outside the repository.
CACHE = Path.home() / ".cache" / "veltzer.github.io" / "indexed.json"


def repo_project() -> str | None:
    """The gcp_project line of .gcp.conf, or None when there is none."""
    if not GCP_CONF.exists():
        return None
    for line in GCP_CONF.read_text(encoding="utf-8").splitlines():
        key, sep, value = line.partition("=")
        if sep and key.strip() == "gcp_project":
            return value.strip()
    return None


def session(project: str | None) -> Session:
    """A requests session carrying the gcloud token and the quota project."""
    result = subprocess.run(
        ["gcloud", "auth", "application-default", "print-access-token"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        sys.exit(f"no gcloud application-default login:\n{result.stderr.strip()}")
    if project is None:
        project = repo_project()
    if not project:
        sys.exit(f"no quota project: pass --project or set gcp_project in {GCP_CONF}")
    http = requests.Session()
    http.headers["Authorization"] = f"Bearer {result.stdout.strip()}"
    http.headers["x-goog-user-project"] = project
    return http


def post(http: Session, url: str, body: dict[str, Any]):
    """POST json and return the decoded answer, or exit with Google's reason.

    A request that times out, loses its connection or gets a server error
    (5xx) is tried RETRIES times in all: one inspection in a few hundred
    stalls (seen 2026-11-20, a read timeout after 60 seconds) or is answered
    "500 Internal error encountered" (seen 2026-12-29, which ended a run
    after 40 pages), and the next attempt answers.
    """
    response = None
    for attempt in range(1, RETRIES + 1):
        if attempt > 1:
            time.sleep(attempt)
        try:
            response = http.post(url, json=body, timeout=TIMEOUT)
        except (requests.Timeout, requests.ConnectionError) as error:
            if attempt == RETRIES:
                sys.exit(f"no answer from {url} in {RETRIES} attempts: {error}")
            continue
        if response.status_code < 500:
            break
    if response is None:
        sys.exit(f"no answer from {url}")
    if response.status_code != 200:
        try:
            message = response.json()["error"]["message"]
        except (ValueError, KeyError):
            message = response.text[:300]
        # Only a refused login or permission is answered by logging in again.
        hint = "\n\nSee the docstring for the one-time login." if response.status_code in (401, 403) else ""
        sys.exit(f"{response.status_code} from {url}\n{message}{hint}")
    return response.json()


def sitemap_urls():
    """Every <loc> of the live sitemap."""
    response = requests.get(SITE + "/sitemap.xml", timeout=TIMEOUT)
    response.raise_for_status()
    return re.findall(r"<loc>([^<]+)</loc>", response.text)


def local_today() -> date:
    """Today's date, local time."""
    return dt.datetime.now().astimezone().date()


def shown_pages(http: Session, days: int):
    """Every page of the property that appeared in a search result."""
    end = local_today()
    start = end - dt.timedelta(days=days)
    url = f"{API}/webmasters/v3/sites/{urllib.parse.quote(PROPERTY, safe='')}/searchAnalytics/query"
    pages = set()
    start_row = 0
    while True:
        rows = post(http, url, {
            "startDate": start.isoformat(),
            "endDate": end.isoformat(),
            "dimensions": ["page"],
            "rowLimit": PAGE_ROWS,
            "startRow": start_row,
        }).get("rows", [])
        pages.update(row["keys"][0] for row in rows)
        if len(rows) < PAGE_ROWS:
            return pages
        start_row += PAGE_ROWS


def inspect(http: Session, page: str):
    """(indexed, coverage state) for one page, as Search Console reports it.

    A page Google would not answer for is reported as not inspected, in the
    list with the unindexed ones, and the run goes on: it is not cached, so
    the next run asks again.
    """
    try:
        status = post(http, f"{API}/v1/urlInspection/index:inspect", {
            "inspectionUrl": page,
            "siteUrl": PROPERTY,
        })["inspectionResult"]["indexStatusResult"]
    except (requests.Timeout, requests.ConnectionError) as error:
        return False, f"not inspected: {type(error).__name__} after {RETRIES} attempts"
    return status.get("verdict") == "PASS", status.get("coverageState", "unknown")


def load_cache(max_age: int) -> dict[str, str]:
    """The cached indexed pages that are still fresh: {url: iso date}."""
    if not CACHE.exists():
        return {}
    oldest = (local_today() - dt.timedelta(days=max_age)).isoformat()
    cached = json.loads(CACHE.read_text(encoding="utf-8"))
    # Strictly newer: an entry is fresh for max_age days, so 0 trusts none,
    # not even one written earlier today.
    return {page: day for page, day in cached.items() if day > oldest}


def save_cache(cache: dict[str, str]) -> None:
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def inspect_all(http: Session, pages: list[str], cache: dict[str, str]):
    """{page: coverage state} for the pages that are not indexed.

    Every indexed verdict goes into the cache, which is saved as the answers
    arrive so that an interrupted run keeps what it paid for.
    """
    today = local_today().isoformat()
    by_page = {}
    pool = ThreadPoolExecutor(max_workers=WORKERS)
    try:
        futures = {pool.submit(inspect, http, page): page for page in pages}
        for done, future in enumerate(as_completed(futures), 1):
            page = futures[future]
            indexed, state = future.result()
            if indexed:
                cache[page] = today
            else:
                by_page[page] = state
            if done % 20 == 0 or done == len(pages):
                save_cache(cache)
                print(f"\rinspected {done} of {len(pages)}", end="", file=sys.stderr, flush=True)
    finally:
        # A request Google refused (a spent quota, a lost login) ends the run
        # through future.result(): the inspections still queued would each be
        # refused the same way, so they are dropped, not sent.
        pool.shutdown(wait=True, cancel_futures=True)
        # A failed request ends the run; the answers since the last save
        # were paid for all the same.
        if pages:
            save_cache(cache)
    if pages:
        print(file=sys.stderr)
    return by_page


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--days", type=int, default=90, help="how far back a search appearance counts (default 90)")
    parser.add_argument("--no-inspect", action="store_true", help="skip the per-page inspection of the pages not seen in search")
    parser.add_argument("--max-age", type=int, default=30, help="days an inspection that said 'indexed' is trusted (default 30; 0 inspects everything again)")
    parser.add_argument("--project", help="Google Cloud quota project (default: gcp_project in .gcp.conf)")
    args = parser.parse_args()

    http = session(args.project)
    try:
        listed = sitemap_urls()
        shown = shown_pages(http, args.days)
    except requests.RequestException as error:
        sys.exit(f"could not ask for the sitemap or the search appearances: {error}")
    cache = load_cache(args.max_age)
    not_shown = [page for page in listed if page not in shown]
    unsettled = [page for page in not_shown if page not in cache]
    print(f"sitemap: {len(listed)} URLs")
    print(f"shown in search in the last {args.days} days: {len(listed) - len(not_shown)}")
    print(f"inspected and indexed in the last {args.max_age} days: {len(not_shown) - len(unsettled)}")

    if args.no_inspect:
        print(f"not settled, not inspected: {len(unsettled)}")
        for page in unsettled:
            print(f"  {urllib.parse.unquote(page)}")
        return 0

    not_indexed = inspect_all(http, unsettled, cache)
    by_state = defaultdict(list)
    for page in unsettled:
        if page in not_indexed:
            by_state[not_indexed[page]].append(page)
    missing = len(not_indexed)
    print(f"inspected now: {len(unsettled)}, of which indexed: {len(unsettled) - missing}")
    print(f"\nindexed: {len(listed) - missing} of {len(listed)}, not indexed: {missing}")
    for state, pages in sorted(by_state.items(), key=lambda item: -len(item[1])):
        print(f"\n{state} ({len(pages)}):")
        for page in pages:
            print(f"  {urllib.parse.unquote(page)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
