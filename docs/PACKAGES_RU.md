# Пакеты Ryzhand (`package.ini`)

«Пакет» в Ryzhand — это папка `/switch/.packages/<имя>/` с файлом `package.ini`, описывающим набор команд. Пакеты отображаются в главном меню в разделе **Пакеты**; каждая секция `[...]` представляет собой пункт меню или команду.

## Минимальный `package.ini`

```ini
;creator=Dimasick-git
;version=1.0.0

[Привет, мир]
notify 'Привет из Ryzhand!'
```

После сохранения в `/switch/.packages/HelloWorld/package.ini` пакет появится в меню.

## Файловые и архивные команды

| Команда | Описание |
| --- | --- |
| `mkdir <path>` / `make <path>` | Создать каталог. |
| `copy <src> <dst>` / `cp <src> <dst>` | Скопировать файл или каталог. |
| `move <src> <dst>` / `mv <src> <dst>` | Переместить файл или каталог. |
| `rename <src> <dst>` | Переименовать файл или каталог. |
| `delete <path>` / `del <path>` | Удалить файл или каталог. |
| `touch <path>` | Создать пустой файл или обновить метку. |
| `mirror-copy <src> <dst>` / `mirror-cp` | Зеркально скопировать структуру каталога. |
| `mirror-delete <src> <dst>` / `mirror-del` | Удалить из `<dst>` файлы, присутствующие в `<src>`. |
| `unzip <archive> <dst>` | Распаковать `.zip`-архив в указанный каталог. |
| `flag <pattern> <outputDir>` | Создать `.flag`-файлы по wildcard-маске. |

## Сеть, уведомления и отладка

| Команда | Описание |
| --- | --- |
| `download <url> <dst>` | Скачать файл по HTTPS/HTTP (с повтором). |
| `download-no-retry <url> <dst>` | Скачать файл без автоматических повторов. |
| `ntp-sync <url>` | Синхронизировать системные часы по NTP. |
| `notify <text> [type=info\|success\|warning\|error] [...]` / `notify-now` | Вывести уведомление. По `type` его включают и выключают в **Настройки → Уведомления**; без него вид определяется по словам текста. |
| `set-footer <value>` | Задать текст нижней подписи для текущего пункта в `config.ini` пакета. |
| `logging` | Включить/управлять логированием выполнения команды. |

## Конфигурации INI и JSON

| Команда | Описание |
| --- | --- |
| `set-ini-val <file> <section> <key> <value>` | Записать значение ключа в `.ini` (синоним `set-ini-value`). |
| `set-ini-key <file> <section> <oldKey> <newKey>` | Переименовать ключ в `.ini`. |
| `set-ini-val-matching-key <file> <pattern> <key> <val>` | Записать значение во все секции, подходящие под маску. |
| `add-ini-section <file> <section>` | Добавить секцию в `.ini`. |
| `rename-ini-section <file> <old> <new>` | Переименовать секцию в `.ini`. |
| `remove-ini-section <file> <section>` | Удалить секцию из `.ini`. |
| `remove-ini-key <file> <section> <key>` | Удалить ключ из `.ini` (также `remove-ini-key-matching-key`). |
| `set-json-val <file> <key> <value>` | Записать значение в JSON (синоним `set-json-value`). |
| `set-json-key <file> <oldKey> <newKey>` | Переименовать ключ в JSON. |

## Hex-патчи и моды

| Команда | Описание |
| --- | --- |
| `hex-by-offset <file> <offset> <hex>` | Записать байты по заданному смещению. |
| `hex-by-string <file> <findStr> <replaceStr>` | Найти ASCII-строку и заменить на другую. |
| `hex-by-decimal <file> <findDec> <replaceDec>` | Заменить десятичное число (также `hex-by-rdecimal` в обратном порядке байт). |
| `hex-by-swap <file> <findHex> <replaceHex>` | Найти и заменить hex-последовательность. |
| `hex-by-custom-offset <file> <pattern> <offset> <hex>` | Заменить байты относительно найденного шаблона (также `hex-by-custom-decimal-offset`, `hex-by-custom-rdecimal-offset`). |
| `pchtxt2ips <src.pchtxt> <dstDir>` | Сконвертировать `.pchtxt`-патч в `.ips`. |
| `pchtxt2cheat <src.pchtxt> [cheatName]` | Сконвертировать `.pchtxt` в чит-файл. |

## Оверлеи, сисмодули и питание

| Команда | Описание |
| --- | --- |
| `open <overlay.ovl> [args...]` | Запустить другой `.ovl`-оверлей с необязательными аргументами. |
| `exec <section> [file.ini]` | Выполнить команды из указанной секции текущего или другого `.ini`. |
| `module start <TID>` / `module stop <TID>` | Запустить или остановить sysmodule по Program ID (поддержка `toolbox.json`). |
| `ipc-exec <service> <cmd>` | Отправить IPC-команду системному сервису. |
| `reboot [boot <name> \| ini <name> \| UMS \| hekate \| payload.bin]` | Перезагрузить консоль (в конфиг Hekate, UMS, меню Hekate или payload). |
| `shutdown` | Выключить консоль. |
| `exit` / `back` / `clear` | Выйти из оверлея, вернуться назад или очистить кеш. |
| `refresh` / `refresh-return` / `refresh-to <target>` | Обновить список меню / вернуться после обновления. |
| `backlight <val>` / `volume <val>` / `set-region <JPN\|USA\|EUR\|AUS>` | Изменить яркость, громкость или регион. |

## Условия, источники данных и директивы

- **Префиксы блоков**: `try:` (продолжать при ошибке), `erista:`, `mariko:`.
- **Standalone-проверки** (поддерживают отрицание с `!` в начале, например `!path_exists`): `path_exists`, `ipc_exists`, `module_exists`, `module_is_active`, `matching_txt_line`, `matching_hex_val`, `matching_ini_val`.
- **Источники списков**: `list_source`, `file_source`, `ini_file_source`, `json_file_source`, `hex_file_source`, модификаторы `filter`, `file_name`, `folder_name`.
- **Директивы секций**: `;mode=toggle` (`on:` / `off:`), `;mode=option`, `;grouping=split`, `;visibility_condition=`, `;toggle_state_condition=`, `;hold=true`, `;device_state=`, `;hos_version=`, `;ams_version=`, `;ram_size_gb=`.
- **Плейсхолдеры**: `{if_null}`, `{if_==}`, `{if_>}`, `{if_version_>=}`, `{crc32(<путь>)}`, `{ovl_version(<путь>)}`.

Готовые рабочие примеры можно посмотреть в каталоге [`../examples/`](../examples/README.md).

## Безопасность

Команды выполняются с правами Atmosphere и имеют прямой доступ к SD-карте. Перед запуском сторонних пакетов проверяйте содержимое `package.ini` — команды вроде `delete` и `hex-by-*` напрямую изменяют файлы на карте памяти.

---
Автор: **Dimasick-git**
