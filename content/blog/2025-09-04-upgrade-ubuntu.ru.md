+++
date = 2025-09-04
description = "Когда штатная утилита обновления Ubuntu отказывает, как это случилось с plucky (25.04), обновляйтесь вручную: уберите сторонние репозитории, направьте ubuntu.sources на новый релиз и сделайте dist-upgrade."
slug = "upgrade-ubuntu"
title = "Как обновить Ubuntu без штатной утилиты обновления"

[taxonomies]
tags = ["ubuntu", "linux", "системное-администрирование"]
+++

## Проблема обновления

Суть проблемы в том, что иногда обновление Ubuntu не проходит.
Так случилось со мной при попытке обновиться до `plucky (25.04)`. Утилита просто падала,
и я пытался переждать в надежде, что в Ubuntu исправят ошибку. Не повезло. В конце концов
я решил обновить систему сам, вручную, и всё сработало как по маслу.

## Решение: ручное обновление

### Синхронизация

Первое, что нужно сделать, — синхронизироваться с предыдущим релизом:

```sh
$ sudo apt update
$ sudo apt dist-upgrade
```

### Отключите сторонние репозитории

Далее нужно вручную отключить в `/etc/apt/sources.list.d` все источники пакетов, кроме Ubuntu.
Обычно я просто создаю папку `/etc/apt/sources.list.moved` и переношу туда всё, кроме Ubuntu.

### Направьте источник Ubuntu на новый дистрибутив

Приведите `/etc/apt/sources.list.d/ubuntu.sources` к следующему содержимому (подставьте имя своего дистрибутива):

```txt
Enabled: yes
Types: deb
URIs: http://us.archive.ubuntu.com/ubuntu
Suites: plucky plucky-updates plucky-security plucky-backports
Components: main restricted universe multiverse
Architectures: amd64
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

### Обновитесь и решите все проблемы

```sh
$ sudo apt update
$ sudo apt dist-upgrade
```

По ходу придётся разбираться с проблемами, но самыми обычными.

### Перезагрузка

Вот и всё.
