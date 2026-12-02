# l4t_reboot *(устарел)*

Вспомогательный скрипт для **Ubuntu L4T** (Linux for Tegra), упрощающий перезагрузку обратно в систему через правку конфигурации Hekate.

> [!NOTE]
> Это утилита для Linux-окружения (не `.ini`-пакет для оверлея). Для перезагрузки напрямую из меню пакетов Ryzhand используйте корневой [`examples/package.ini`](../package.ini).

## Возможности

- Резервное копирование и обновление `/media/<user>/SWITCH SD1/bootloader/hekate_ipl.ini`.
- Скрипт установки [`install.sh`](install.sh) и основной Python-скрипт [`l4t_reboot.py`](l4t_reboot.py).

## Использование

1. Убедитесь, что в `hekate_ipl.ini` настроена третья запись загрузки для Ubuntu L4T.
2. Запустите `install.sh` или выполните `python3 l4t_reboot.py` в среде Ubuntu L4T.

## Лицензия

Распространяется под лицензией CC-BY-4.0 (см. [`SUB_LICENSE`](../../SUB_LICENSE)). Copyright (c) 2023 ppkantorski. Modifications (c) 2023-2026 Dimasick-git.
