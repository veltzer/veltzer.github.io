"""Tests for import_cv.py: the public CV loses exactly its phone line."""

import pytest

import import_cv

EN = "## Contact\n\n- +972-50-1234567 (Mobile)\n- <me@example.com>\n\n## Summary\n"
HE = "## פרטי התקשרות\n\n- 972-50-1234567+ (נייד)\n- <me@example.com>\n"


@pytest.mark.parametrize("text", [EN, HE])
def test_strips_the_phone_line(text: str) -> None:
    public = import_cv.strip_phone(text)
    assert "1234567" not in public
    assert "<me@example.com>" in public
    assert len(public.splitlines()) == len(text.splitlines()) - 1


def test_fails_without_a_phone_line() -> None:
    with pytest.raises(ValueError, match="found 0"):
        import_cv.strip_phone("## Contact\n\n- <me@example.com>\n")


def test_fails_on_two_phone_lines() -> None:
    with pytest.raises(ValueError, match="found 2"):
        import_cv.strip_phone(EN + "- +972-3-1234567 (Office)\n")
