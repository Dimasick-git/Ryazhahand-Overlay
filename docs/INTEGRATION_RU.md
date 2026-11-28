# Интеграция с экосистемой Ryzha

**Ryzhand Overlay** (`Dimasick-git/Ryazhahand-Overlay`) — корневой элемент семейства оверлеев и системных утилит для Nintendo Switch (Atmosphere CFW). Проекты экосистемы используют общую библиотеку UI, сетевых и файловых утилит [`libryazhahand`](https://github.com/Dimasick-git/libryazhahand) / [`libryazhahand-deko`](https://github.com/Dimasick-git/libryazhahand-deko) и системный загрузчик [`nx-ovlloader`](https://github.com/Dimasick-git/nx-ovlloader).

## Связанные проекты

| Проект | Репозиторий | Назначение |
| --- | --- | --- |
| **Ryzhand Overlay** | [`Dimasick-git/Ryazhahand-Overlay`](https://github.com/Dimasick-git/Ryazhahand-Overlay) | Корневое Tesla-меню, движок `.ini`-пакетов, лаунчер `.ovl` и управление LED |
| **libryazhahand / libryazhahand-deko** | [`Dimasick-git/libryazhahand`](https://github.com/Dimasick-git/libryazhahand) / [`libryazhahand-deko`](https://github.com/Dimasick-git/libryazhahand-deko) | Библиотека UI (`tsl::`), утилиты (`ult::`) и слой GPU-размытия (`libglass` / `deko3d`) |
| **nx-ovlloader** | [`Dimasick-git/nx-ovlloader`](https://github.com/Dimasick-git/nx-ovlloader) | Загрузчик оверлеев с пулом Applet и поддержкой релоадера (`Ryazhahand-Reload.nro`) |
| **RCU** | [`Dimasick-git/RCU`](https://github.com/Dimasick-git/RCU) | Разгон, напряжения, тайминги и мониторинг Tegra X1+ |
| **RyazhaTune** | [`Dimasick-git/RyazhaTune`](https://github.com/Dimasick-git/RyazhaTune) | Фоновый аудиоплеер для Switch |
| **Ryazha-Status-Monitor** | [`Dimasick-git/Ryazha-Status-Monitor`](https://github.com/Dimasick-git/Ryazha-Status-Monitor) | Оверлей мониторинга температур, частот и FPS |

## Архитектура стека

```text
               ┌───────────────────────────────────┐
               │        nx-ovlloader (CFW)         │
               └─────────────────┬─────────────────┘
                                 ▼
               ┌───────────────────────────────────┐
               │       Ryzhand Overlay (.ovl)      │
               │ • лаунчер .ovl и .ini-пакеты      │
               │ • настройки, обои, звуки, LED UI  │
               └────────┬─────────────────┬────────┘
                        │                 │
             запуск .ovl│                 │sdmc:/config/ryazhahand/led.ini
                        ▼                 ▼
        ┌──────────────────────┐   ┌──────────────────────┐
        │   Сторонние оверлеи  │   │   Ryazha-LED (.nsp)  │
        │  RCU / StatusMonitor │   │   0100000000000ED1   │
        └───────────┬──────────┘   └──────────────────────┘
                    │
                    ▼
        ┌──────────────────────────────────────────┐
        │   libryazhahand / libryazhahand-deko     │
        │   tsl:: UI  •  ult:: утилиты  • libglass │
        └──────────────────────────────────────────┘
```

## Общая зависимость `libryazhahand`

Оверлеи семейства подключают библиотеку через подмодуль `lib/libryazhahand/` и файл правил `ryazhahand.mk`:

```makefile
include ${TOPDIR}/lib/libryazhahand/ryazhahand.mk
```

В `Ryzhand Overlay` (начиная с `2.5.2`) в корневом `Makefile` также включается директива `USING_GLASS_DIRECTIVE := 1`, задействующая `libglass` (`deko3d`) для живого размытия кадра игры и меню HOME под интерфейсом оверлеев.

Обновление подмодуля вручную:

```sh
git submodule update --remote lib/libryazhahand
git commit -am "deps: bump libryazhahand"
```

## Запуск других оверлеев из Ryzhand

В разделе **Оверлеи** перечисляются все `.ovl`-модули из `/switch/.overlays/`. При выборе `A` Ryzhand передаёт управление целевому оверлею и сохраняет состояние возврата (`B` возвращает в меню Ryzhand). Публичный namespace `tsl::` сохранён совместимым как со сборками на `libryazhahand`, так и с классическими оверлеями на `libtesla`. В `.ini`-пакетах для вызова других оверлеев используется команда `open <путь_к_ovl> [аргументы]`.

## Взаимодействие с `Ryazha-LED`

- **Со стороны оверлея** (`source/ryazha_led/`) — сохраняет параметры в `/config/ryazhahand/led.ini`.
- **Со стороны sysmodule** (`extra/sysmodules/ryazha-led/`, Title ID `0100000000000ED1`) — отслеживает изменения `led.ini` и в зависимости от модели консоли управляет либо GPIO PWM (Switch Lite), либо `hidsys` notification LED (Switch / OLED). Подробности в [`RYAZHA_LED.md`](RYAZHA_LED.md).

---
Автор: **Dimasick-git**
