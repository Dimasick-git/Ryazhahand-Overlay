# Ryazha-LED

Единый модуль управления подсветкой Nintendo Switch в составе **Ryzhand Overlay** (`Ryazhahand-Overlay`).

- **Автор**: **Dimasick-git**
- **Лицензия**: **GPL-2.0** (оверлейная часть), **MIT** (sysmodule в [`extra/sysmodules/ryazha-led/`](../extra/sysmodules/ryazha-led/))
- **Версия API**: `2.3.0+`
- **Расположение в коде**: `source/ryazha_led/` и `extra/sysmodules/ryazha-led/`

## Назначение и архитектура

Раньше в экосистеме использовались два отдельных модуля: `liteswitch-led` (GPIO PWM кнопки HOME для Switch Lite) и `sys-notif-LED` (управление LED Joy-Con через `hidsys`). **Ryazha-LED** объединяет оба решения в один бинарный sysmodule (`Title ID: 0100000000000ED1`) и общий C++-интерфейс:

- **Единый конфиг**: `sdmc:/config/ryazhahand/led.ini`.
- **Без лишних trigger-файлов**: встроенный sysmodule сам отслеживает изменение содержимого `led.ini`, поэтому анимация (`Fade` / `Pulse`) не сбрасывается повторными перезапусками. *(Для совместимости со старыми Lite-сборками дополнительно поддерживается запись `/config/led-control/config.txt`.)*
- **Автоопределение модели консоли**: через `setsysGetProductModel` на Switch Lite (`Hoag`) используется GPIO-ветка, а на обычной Switch / OLED — `hidsysSetNotificationLedPattern`.
- **Разделение ролей**: оверлей не обращается к железу напрямую, а только сохраняет настройки в `led.ini`.

## Структура файлов

```text
source/ryazha_led/
├── ryazha_led.hpp   — публичный C++ API (namespace ryz::led)
└── ryazha_led.cpp   — чтение/запись led.ini и совместимого Lite-конфига

extra/sysmodules/ryazha-led/
├── source/main.cpp  — фоновый sysmodule (0100000000000ED1)
├── ryazha-led.json  — NPDM-конфиг
├── toolbox.json     — метаданные для менеджеров sysmodules
├── Makefile         — сборка под devkitA64 / libnx
└── LICENSE          — атрибуция MIT (Zach van Welzen, Xc987)
```

В корневом `Makefile` каталог `source/ryazha_led` подключён в `SOURCES` и `INCLUDES`.

## Публичный API (`namespace ryz::led`)

```cpp
enum class Mode : uint8_t {
    Off     = 0,  // подсветка выключена
    Solid   = 1,  // ровное свечение
    Pulse   = 2,  // пульсация
    Fade    = 3,  // плавное затухание/нарастание
    OnPress = 4,  // короткий импульс при нажатии кнопки
};

enum class Target : uint8_t {
    Auto       = 0,  // авто-детект: на Lite — все LED, иначе Joy-Con
    HomeButton = 1,  // только LED кнопки HOME
    JoyConL    = 2,
    JoyConR    = 3,
    LiteAll    = 4,  // Switch Lite — единственный сегмент LED
};

struct Settings {
    Mode     mode            = Mode::Off;
    Target   target          = Target::Auto;
    uint8_t  brightness      = 80;    // 0..100 %
    uint32_t pulseIntervalMs = 500;   // период пульсации, мс
    uint8_t  colorR = 0xFF, colorG = 0xFF, colorB = 0xFF; // RGB для Joy-Con LED
};

bool isLiteDetected();                  // авто-детект Switch Lite
Settings load();                        // прочитать led.ini (defaults если файла нет)
bool save(const Settings& s);           // записать led.ini
const char* modeName(Mode m);           // локализованное имя режима для UI
const char* targetName(Target t);       // локализованное имя цели для UI
```

## Формат `sdmc:/config/ryazhahand/led.ini`

```ini
# sdmc:/config/ryazhahand/led.ini
mode=pulse
target=auto
brightness=80
pulse_interval=500
color_r=255
color_g=64
color_b=0
```

Файл хранится в плоском формате `ключ=значение` (без секций); строки, начинающиеся с `#` или `;`, игнорируются, а `brightness` ограничивается диапазоном `0..100`.

## Управление из интерфейса оверлея

Раздел **СВЕЧЕНИЕ LED** расположен в **Настройки → Настройки интерфейса → Прочее → Функции**. В интерфейсе доступны ползунки **Режим** (`Выкл / Постоянно / Пульсация / Плавный / При нажатии`) и **Яркость** (`0–100%` с шагом `5%`). Дополнительные параметры (`target`, `pulse_interval`, RGB) можно задать напрямую в `led.ini`.

## Совместимость и сборка

- **Sysmodule `ryazha-led`** (`0100000000000ED1`) автоматически собирается скриптом [`scripts/build_ryazha_led.sh`](../scripts/build_ryazha_led.sh) при выполнении `make` и пакуется в `out/atmosphere/contents/0100000000000ED1/`.
- **RyazhaTune** может читать тот же `led.ini` для синхронизации состояния подсветки.
- Для сборки самого оверлея без сборки sysmodule (например, если нет полного окружения или нужно пропустить этот шаг) используйте:

```sh
LED_SKIP_FETCH=1 make
```

В этом режиме архив собирается без `atmosphere/contents/0100000000000ED1/`: оверлей продолжит сохранять `led.ini`, но аппаратно подсветка не изменится, пока sysmodule не будет установлен отдельно.

> [!NOTE]
> API `ryz::led` стабилен начиная с версии `2.3.0`; новые поля добавляются в `Settings` с сохранением совместимости со старыми файлами `led.ini`. При переходе со старых сборок удалите устаревшие папки `0100000000000895` и `0100000000000FED` из `/atmosphere/contents/`.
