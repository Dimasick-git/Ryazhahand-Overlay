# Примеры пакетов Ryzhand

Подборка готовых `.ini`-пакетов и шаблонов для **Ryzhand Overlay**. Папки с файлом `package.ini` копируются в `/switch/.packages/` на SD-карте и запускаются из раздела **Пакеты**. Синтаксис команд описан в [`../docs/PACKAGES_RU.md`](../docs/PACKAGES_RU.md).

## Содержимое каталога

| Каталог / файл | Назначение |
| --- | --- |
| [`package.ini`](package.ini) | Базовый пример перезагрузки (`HOS Reboot`, `L4T Reboot`, `Shutdown`) через `/bootloader/hekate_ipl.ini` |
| [`Broomstick/`](Broomstick/README.md) | Быстрое скрытие и возврат оверлеев и пакетов (перенос в `.offload/`) |
| [`Cool Curves/`](Cool%20Curves/README.md) | Настройка температурных кривых охлаждения в `/atmosphere/config/system_settings.ini` |
| [`Easy Installer/`](Easy%20Installer/README.md) | Установка оверлеев, пакетов и музыки из JSON-списков и GitHub Releases |
| [`Host Guard/`](Host%20Guard/README.md) | Включение/отключение блокировки серверов телеметрии для `emuMMC` и `sysMMC` (`/atmosphere/hosts/`) |
| [`Memory Config/`](Memory%20Config/) | Настройка размеров буферов и heap-памяти интерпретатора в `/config/ryazhahand/config.ini` |
| [`Mod Master/`](Mod%20Master/README.md) | Включение/отключение `exeFS`-патчей, content-модов и модов `21:9` |
| [`OC Toolkit/`](OC%20Toolkit/README.md) | Настройка частот, напряжений и таймингов `loader.kip` для Mariko *(устарел)* |
| [`l4t_reboot/`](l4t_reboot/README.md) | Вспомогательный Python-скрипт для перезагрузки из Ubuntu L4T (`l4t_reboot.py`, `install.sh`) |

## Использование как шаблон

Скопируйте нужную папку в `/switch/.packages/<ИмяПакета>/`, отредактируйте `package.ini` под свои задачи и обновите список пакетов в меню Ryzhand.

---
Copyright (c) 2024 ppkantorski. Ryzha-адаптация: **Dimasick-git**
