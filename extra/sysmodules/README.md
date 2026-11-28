# extra/sysmodules/

Системные модули для `atmosphere/contents/`, поставляемые в составе **Ryzhand Overlay** (`Ryazhahand-Overlay`). Они запускаются в фоне под управлением Atmosphere CFW и взаимодействуют с разделом «СВЕЧЕНИЕ LED» в настройках оверлея.

## `ryazha-led` (объединённый sysmodule)

- **Title ID**: `0100000000000ED1`
- **Лицензия**: MIT (см. [`ryazha-led/LICENSE`](ryazha-led/LICENSE))
- **Исходный код**: [`ryazha-led/source/`](ryazha-led/source/), автоматически собирается при `make` скриптом `scripts/build_ryazha_led.sh`.
- **Конфигурация**: `/config/ryazhahand/led.ini` (записывается через UI оверлея).
- **Применение настроек**: sysmodule самостоятельно отслеживает изменения значений в `led.ini`; отдельный trigger-файл не требуется.

### Принцип работы

При старте sysmodule вызывает `setsysGetProductModel` и выбирает подходящий аппаратный путь:

| Модель консоли | Аппаратный бэкенд |
| --- | --- |
| Switch Lite (`SetSysProductModel_Hoag`) | GPIO pad `Y,5` (ШИМ управления LED кнопки HOME) |
| Erista / Mariko / OLED | `hidsysSetNotificationLedPattern` (LED уведомлений Joy-Con) |

Единый файл `led.ini` обслуживает все ревизии консоли без ручного выбора платформы.

### Объединение исходных проектов

Вместо двух отдельных модулей теперь используется один бинарь, объединяющий код двух MIT-проектов:

- [liteswitch](https://github.com/zachvanwelzen/liteswitch) — управление GPIO PWM для Switch Lite (Zach van Welzen).
- [sys-notif-LED](https://github.com/Xc987/sys-notif-LED) — управление `hidsys` notification LED для Switch / OLED (Xc987).

Полные атрибуции MIT приведены в [`ryazha-led/LICENSE`](ryazha-led/LICENSE).

### Локальная сборка без sysmodule

Если требуется собрать оверлей без сборки `ryazha-led`:

```sh
LED_SKIP_FETCH=1 make
```

Выходной каталог `out/` будет содержать оверлей и ресурсы без `atmosphere/contents/0100000000000ED1/`. Сам оверлей продолжит сохранять `led.ini`, но аппаратно подсветка заработает только после установки sysmodule.

### Структура `ryazha-led/`

```text
extra/sysmodules/ryazha-led/
├── Makefile          — сборка под devkitA64 / libnx
├── ryazha-led.json   — NPDM-конфигурация и Title ID 0100000000000ED1
├── toolbox.json      — метаданные для менеджеров sysmodules
├── LICENSE           — лицензия MIT и атрибуции
└── source/main.cpp   — автодетект консоли и GPIO/hidsys диспетчер
```

### Устаревшие sysmodules

В ранних версиях поставлялись два отдельных бинаря: `atmosphere/contents/0100000000000895/` (`sys-notif-LED`) и `atmosphere/contents/0100000000000FED/` (`liteswitch`). Они заменены единым модулем `0100000000000ED1`. При обновлении со старой сборки удалите эти две папки вручную.

---
Автор: **Dimasick-git**
