<p align="center">
  <img src=".pics/ryazhahand.png" width="160" alt="Логотип Ryzhand Overlay">
</p>

<h1 align="center">Ryzhand Overlay</h1>

<p align="center">
  Самостоятельное Tesla-меню для Nintendo Switch (Atmosphere CFW) на базе <a href="https://github.com/Dimasick-git/libryazhahand-deko">libryazhahand</a> — гибкий интерпретатор <code>.ini</code>-пакетов и лаунчер других оверлеев с живым размытием фона через GPU (<code>deko3d</code>), модулем подсветки <strong>Ryazha-LED</strong>, звуковыми пакетами и PNG-обоями.
</p>

<p align="center">
  <a href="https://github.com/Dimasick-git/Ryazhahand-Overlay/releases/latest"><img src="https://img.shields.io/github/v/release/Dimasick-git/Ryazhahand-Overlay?style=flat-square&label=%D0%A0%D0%B5%D0%BB%D0%B8%D0%B7&color=d97706" alt="Последний релиз"></a>
  <a href="https://github.com/Dimasick-git/Ryazhahand-Overlay/releases"><img src="https://img.shields.io/github/downloads/Dimasick-git/Ryazhahand-Overlay/total?style=flat-square&label=%D0%A1%D0%BA%D0%B0%D1%87%D0%B8%D0%B2%D0%B0%D0%BD%D0%B8%D0%B9&color=2e7d32" alt="Всего скачиваний"></a>
  <img src="https://img.shields.io/badge/Switch-Atmosphere%20%7C%20HOS%2016.0.0%2B-E60012?style=flat-square&logo=nintendoswitch&logoColor=white" alt="Nintendo Switch Atmosphere HOS 16.0.0+">
  <img src="https://img.shields.io/badge/%D0%AF%D0%B7%D1%8B%D0%BA%D0%B8-14%20(RU)-2563eb?style=flat-square" alt="14 языков, русский по умолчанию">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Dimasick-git/Ryazhahand-Overlay?style=flat-square&label=%D0%9B%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F&color=475569" alt="Лицензия GPL-2.0"></a>
</p>

<p align="center">
  <a href="#возможности">Возможности</a>
  · <a href="#установка">Установка</a>
  · <a href="#использование">Использование</a>
  · <a href="#документация">Документация</a>
  · <a href="#сборка-из-исходников">Сборка</a>
  · <a href="#экосистема-ryzha">Экосистема</a>
  · <a href="docs/CHANGELOG_RU.md">Изменения</a>
</p>

---

## Возможности

### Движок `.ini`-пакетов
- **Файловые операции на SD без выхода в HBL**: `mkdir`, `copy`, `move`, `delete`, `rename`, `touch`, `unzip`, зеркалирование каталогов (`mirror-copy`, `mirror-delete`).
- **Сеть и синхронизация времени**: `download` / `download-no-retry` по HTTPS с опциональной авто-NTP-синхронизацией (`ntp-sync`) перед загрузками.
- **Правка конфигов и динамические источники**: `set-ini-val` / `set-json-val` (создание, переименование и удаление секций/ключей), источники данных `list_source`, `file_source`, `ini_file_source`, `json_file_source`, `hex_file_source` с wildcard-масками.
- **Патчи бинарных файлов и модов**: `hex-by-offset`, `hex-by-string`, `hex-by-decimal`, `hex-by-custom-offset`, конвертация `pchtxt2ips` и `pchtxt2cheat`.
- **Управление системой и оверлеями**: запуск других `.ovl` (`open`), запуск `.ini`-сценариев (`exec`), управление сисмодулями (`module start/stop <TID>`, `ipc-exec`), перезагрузка в Hekate/конфиги/UMS (`reboot`, `shutdown`).
- **Условия и директивы**: плейсхолдеры `{if_null}`, `{if_==}`, `{if_>}`, `{if_version_>=}`, `{crc32(...)}`, `{ovl_version(...)}`; проверки `path_exists`, `ipc_exists`, `module_exists`, `module_is_active`, `matching_txt_line`, `matching_hex_val`, `matching_ini_val` (включая отрицания `!`); директивы `;visibility_condition=`, `;toggle_state_condition=`, `;hold=true`, `;device_state=`, `;hos_version=`, `;ams_version=`, `;ram_size_gb=`, блоки `erista:`, `mariko:`, `try:`.

### Оформление, GPU-стекло и интерфейс
- **Живой размытый фон через GPU (`libglass` / `deko3d`)**: размытие игры и меню HOME под интерфейсом (ползунок **«Размытие GPU»** в настройках темы, поддерживается в актуальной ветке `2.5.2`).
- **Темы и стиль Switch 2**: 18+ встроенных тем (по умолчанию `Ryazha_Amber_mode`), скруглённый стиль Switch 2, динамический логотип, цветовые таблицы, свой цвет текста (три ползунка и образец) и анимация списка.
- **PNG-обои**: загрузка пользовательских `.png` из `/config/ryazhahand/wallpapers/` с декодированием `libpng` на лету и цветовыми фильтрами (`Normal`, `Red`, `Green`, `Blue`, `Sepia`, `Invert`).
- **Звуковые пакеты и отклик**: `.zip`-паки с WAV-звуками из `/config/ryazhahand/sounds/` (встроенный `default.zip` работает сразу из коробки), раздельные тумблеры (навигация, подтверждение, отмена, упор) и виброотклик.
- **Виджет и читалка TXT**: настраиваемый виджет (часы, сеть, батарея, температура SoC и PCB, фон и рамка), а также встроенная **читалка TXT** (`/switch/RyazhenkaAI/data/`, UTF-8 перенос строк, смена шрифта).
- **14 языков**: полная локализация меню (`ru` по умолчанию, `en`, `uk`, `de`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `zh-cn`, `zh-tw`).

### Управление, уведомления и Ryazha-LED
- **Управление и ввод**: навигация левым стиком, настройка времени удержания `A` (`0.5–5.0 с`), открытие жестом свайпа (`swipe_to_open`), режим панели справа и поддержка контроллеров в стиле **GameCube** (`NpadGc`).
- **Уведомления**: своя страница настроек — какие сообщения показывать (информация, успешные действия, предупреждения, ошибки), сколько они висят и сколько их видно сразу, тихий режим, сообщения других программ (`.notify`).
- **Лаунчер оверлеев и обновления**: список других `.ovl` с избранным (`X`), проверка обновлений оверлеев одной кнопкой и встроенное обновление самого Ryzhand (`payloads/ryzhand_updater.bin` + `sdout.zip`).
- **Ryazha-LED (`0100000000000ED1`)**: единый фоновый sysmodule с автоопределением ревизии консоли — GPIO PWM кнопки HOME на Switch Lite и `hidsys` notification LED Joy-Con на Erista / Mariko / OLED. Режимы: **Выкл / Постоянно / Пульсация / Плавный / При нажатии** + яркость (`0–100%`). Подробнее — [`docs/RYAZHA_LED.md`](docs/RYAZHA_LED.md).

---

## Установка

1. Убедитесь, что на консоли установлена **Atmosphere CFW** и прошивка **HOS 16.0.0+**.
2. Скачайте актуальный **`sdout.zip`** со страницы [Releases](https://github.com/Dimasick-git/Ryazhahand-Overlay/releases/latest).
3. Распакуйте содержимое архива в **корень SD-карты** с заменой файлов.
4. Перезагрузите консоль и откройте меню комбинацией **`L + R + D-pad ↑`** (или свайпом, если включён в настройках; комбинацию можно сменить в **Настройки → Комбинация**).

### Что входит в `sdout.zip`

| Путь в архиве | Назначение |
| --- | --- |
| `switch/.overlays/ovlmenu.ovl` | Основной оверлей **Ryzhand** |
| `switch/Ryazhahand-Reload/Ryazhahand-Reload.nro` | Хелпер перезагрузки из состава `nx-ovlloader` |
| `atmosphere/contents/420000000007E51A/` и `420000000007E51B/` | Загрузчик оверлеев [`nx-ovlloader`](https://github.com/Dimasick-git/nx-ovlloader) |
| `atmosphere/contents/0100000000000ED1/` | Sysmodule [`Ryazha-LED`](docs/RYAZHA_LED.md) |
| `atmosphere/exefs_patches/audio_mastervolume/*.ips` | IPS-патчи регулировки общей громкости |
| `config/ryazhahand/` | Конфиг (`config.ini`), 14 языков (`lang/*.json`), темы (`themes/*.ini`), звуки (`sounds/default.zip`), апдейтер (`payloads/ryzhand_updater.bin`) |

> [!NOTE]
> При обновлении со старых сборок, где использовались два отдельных LED-сисмодуля (`atmosphere/contents/0100000000000895/` и `0100000000000FED/`), удалите эти две папки вручную, чтобы не конфликтовать с единым модулем `0100000000000ED1`.

---

## Использование

- **Пакеты** — все папки вида `/switch/.packages/<имя>/` с файлом `package.ini`. Подробный справочник команд — [`docs/PACKAGES_RU.md`](docs/PACKAGES_RU.md), готовые примеры — [`examples/`](examples/README.md).
- **Оверлеи** — другие `.ovl` из `/switch/.overlays/` (`A` — запуск, `X` — добавить в избранное).
- **Настройки** — горячие клавиши, язык, тема, звуки, обои, виджет, размытие GPU, Ryazha-LED и обновления. Описание экранов — [`docs/UI_RU.md`](docs/UI_RU.md).

Минимальный `/switch/.packages/HelloWorld/package.ini`:

```ini
[Привет, мир]
notify 'Привет из Ryzhand!'
```

---

## Документация

| Документ | Содержание |
| --- | --- |
| [`docs/UI_RU.md`](docs/UI_RU.md) | Навигация, комбинации клавиш, все разделы настроек и читалка TXT |
| [`docs/PACKAGES_RU.md`](docs/PACKAGES_RU.md) | Формат `package.ini`, команды, условия, директивы и плейсхолдеры |
| [`docs/NOTIFICATIONS_RU.md`](docs/NOTIFICATIONS_RU.md) | Как программе показать своё сообщение или ход загрузки поверх игры |
| [`docs/RYAZHA_LED.md`](docs/RYAZHA_LED.md) | Архитектура Ryazha-LED, API `ryz::led`, формат `led.ini` и сборка sysmodule |
| [`docs/INTEGRATION_RU.md`](docs/INTEGRATION_RU.md) | Интеграция с экосистемой Ryzha и библиотекой `libryazhahand` |
| [`docs/CHANGELOG_RU.md`](docs/CHANGELOG_RU.md) | История изменений по релизам |
| [`docs/RELEASE_NOTES_DEKO3D.md`](docs/RELEASE_NOTES_DEKO3D.md) | Заметки к ветке `2.5.2` с размытием через `deko3d` (`libglass`) |
| [`examples/README.md`](examples/README.md) | Каталог готовых примеров пакетов |
| [`extra/README.md`](extra/README.md) | Скрипты для ПК (`pchtxt2ips`, `rar2zip`, уведомления по FTP) и sysmodules |

---

## Сборка из исходников

Для локальной сборки требуется окружение **devkitPro / devkitA64** (`libnx` и библиотеки `switch-curl`, `switch-zlib`, `switch-libpng`, `switch-mbedtls`, `switch-bzip2`, `switch-libjpeg-turbo`, `switch-glm`, `switch-libjson-c`).

```sh
git clone --recurse-submodules https://github.com/Dimasick-git/Ryazhahand-Overlay.git
cd Ryazhahand-Overlay
export DEVKITPRO=/opt/devkitpro
make
```

Итог сборки размещается в `out/` (`switch/.overlays/ovlmenu.ovl`, локали, темы, звуки, sysmodule и `nx-ovlloader`). Для упаковки готового архива используется `scripts/package_sdout.sh`:

```sh
bash scripts/package_sdout.sh out release/sdout.zip
```

Дополнительные флаги сборки:
- `LED_SKIP_FETCH=1 make` — пропустить сборку sysmodule `Ryazha-LED`.
- `UPSTREAM_SKIP_FETCH=1 make` — не собирать `nx-ovlloader` из подмодуля.
- `UPSTREAM_SKIP_ASSETS=1 make` — быстрая сборка оверлея без копирования ассетов в `out/`.

В репозитории настроены CI/CD workflow в [`.github/workflows/`](.github/workflows/): `build.yml` (проверка сборки), `release.yml` (публикация `sdout.zip` с автоизвлечением заметок из `docs/CHANGELOG_RU.md`) и `sync_submodules.yml` (периодическая синхронизация подмодулей с проверочной сборкой). Ассеты по умолчанию собирает [`scripts/bundle_upstream_assets.sh`](scripts/bundle_upstream_assets.sh) поверх локальных конфигов из [`config/ryazhahand/`](config/ryazhahand/).

---

## Экосистема Ryzha

| Проект | Назначение |
| --- | --- |
| [`libryazhahand-deko`](https://github.com/Dimasick-git/libryazhahand-deko) | Базовая библиотека интерфейса Tesla (`tsl::`), утилит (`ult::`) и GPU-стекла (`libglass`) |
| [`nx-ovlloader`](https://github.com/Dimasick-git/nx-ovlloader) | Системный загрузчик оверлеев и релоадер |
| [`RCU`](https://github.com/Dimasick-git/RCU) | Разгон, вольтажи, тайминги и мониторинг Tegra X1+ |
| [`RyazhaTune`](https://github.com/Dimasick-git/RyazhaTune) | Фоновый аудиоплеер для Switch |
| [`Ryazha-Status-Monitor`](https://github.com/Dimasick-git/Ryazha-Status-Monitor) | Мониторинг температур, частот и FPS |

---

## Лицензия и благодарности

- Основной код оверлея распространяется под лицензией **GPL-2.0** ([`LICENSE`](LICENSE)).
- Сисмодуль `Ryazha-LED` распространяется под лицензией **MIT** ([`extra/sysmodules/ryazha-led/LICENSE`](extra/sysmodules/ryazha-led/LICENSE); основан на проектах `liteswitch` от Zach van Welzen и `sys-notif-LED` от Xc987).
- Автор проекта и доработок (Ryzhand, `Ryazha-LED`, аудиопаки, PNG-обои, читалка TXT, стекло `deko3d`) — **Dimasick-git**. В основе — открытый код **ppkantorski** и контрибьюторов (полные атрибуции — [`common/README.md`](common/README.md) и [`SUB_LICENSE`](SUB_LICENSE)).

<!--RYAZHENKA-ECOSYSTEM-->

## Экосистема Ryazhenka

[![Ryazhenka CFW](https://img.shields.io/badge/Ryazhenka-CFW-c55a2b?style=for-the-badge&logo=nintendoswitch&logoColor=white)](https://github.com/Dimasick-git/Ryzhenka)
[![экосистема все проекты](https://img.shields.io/badge/%D1%8D%D0%BA%D0%BE%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0-%D0%B2%D1%81%D0%B5%20%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D1%8B-3e6b48?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Dimasick-git/Ryzhenka#-экосистема)
[![Telegram сообщество](https://img.shields.io/badge/Telegram-%D1%81%D0%BE%D0%BE%D0%B1%D1%89%D0%B5%D1%81%D1%82%D0%B2%D0%BE-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/Ryazhenkacfw)

**Ryzhand Overlay** — часть **Ryazhenka CFW**, раздел «Оверлеи и библиотека».

- **Использует:**
  - [libryazhahand-deko](https://github.com/Dimasick-git/libryazhahand-deko)
  - [nx-ovlloader](https://github.com/Dimasick-git/nx-ovlloader)
- **Используется в:**
  - [Switch Lite Rumble](https://github.com/Dimasick-git/Switch-lite-Rumble)
  - [Ryazhenkabestcfw Tuner](https://github.com/Dimasick-git/Ryazhenkabestcfw-Tuner)
- Карта связей и все проекты — в [хабе Ryzhenka](https://github.com/Dimasick-git/Ryzhenka#-экосистема).

EN: part of the [Ryazhenka CFW](https://github.com/Dimasick-git/Ryzhenka) ecosystem for Nintendo Switch.

<!--/RYAZHENKA-ECOSYSTEM-->
