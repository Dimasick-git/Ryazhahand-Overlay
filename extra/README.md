# extra/

Вспомогательные скрипты для ПК и фоновые системные модули (`sysmodules`), дополняющие **Ryzhand Overlay** (`Ryazhahand-Overlay`).

## Скрипты для ПК

| Скрипт | Назначение | Зависимости |
| --- | --- | --- |
| [`pchtxt2ips.py`](pchtxt2ips.py) | Конвертер `.pchtxt`-патчей в бинарный формат `.ips` | Python 3.10+ (только stdlib) |
| [`rar2zip.py`](rar2zip.py) | Рекурсивная перепаковка `.rar`-архивов в `.zip` | Python 3.10+, `pyunpack` и WinRAR / 7-Zip / `p7zip` |
| [`ryazhahand_notify.py`](ryazhahand_notify.py) | Интерактивная отправка `.notify`-уведомлений на консоль по **FTP** в `/config/ryazhahand/notifications/` | Python 3.10+, `prompt_toolkit` |

## Sysmodules

Подробности по системным модулям для `atmosphere/contents/` — в [`sysmodules/README.md`](sysmodules/README.md). Основной модуль — `ryazha-led` (управление подсветкой Joy-Con и кнопки HOME на Switch Lite).

---
Автор: **Dimasick-git**
