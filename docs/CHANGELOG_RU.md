# Changelog

Все заметные изменения **Ryzhand Overlay** (`Ryazhahand-Overlay`). Формат заголовков `## [vX.Y.Z]`
используется workflow'ом релиза (`.github/workflows/release.yml`) для
автоизвлечения заметок к релизу.

## [v2.6.1] — 2026-12-21

- Часы панели читают пользовательское время и часовой пояс Switch при обновлении показаний. После смены пояса или синхронизации не нужно перезапускать оверлей.
- Ручная синхронизация и синхронизация перед загрузками сверяют ответы двух NTP-серверов. При таймауте или расхождении больше трёх секунд часы остаются без изменений.
- Синхронизация использует отдельный сеанс системных часов. Настройки других потоков сохраняются.

Для автоматической синхронизации в HOME 1.1.9 включите «Настройки → Система → Дата и время → Синхронизация через интернет». Регион задаётся на консоли. Для ручного запроса в панели выберите NTP в инструментах.

## [v2.6.0] — 2026-12-12

Большой выпуск: живое размытие фона на видеочипе, перенос Ultrahand 2.5.4–2.6.3, перетаскивание окон оверлеев и
закреплённая сборка релиза. Заменяет так и не вышедшую 2.5.2.

### Размытие GPU (стекло)
- **Живой размытый фон игры и меню HOME.** Интерфейс выводит видеочип (deko3d), фон под окном — кадр, который сейчас
  показывает экран, размытый в несколько ступеней (dual Kawase) с возвратом насыщенности. Обновляется с каждым новым
  кадром сцены — до частоты экрана.
- **Сила размытия** — ползунок «Размытие GPU» в настройках оформления: Выкл · 1…8, по умолчанию 5. Меняется на лету —
  в меню и в совместимых оверлеях, без перезапуска.
- **Стекло в играх.** Кадр игры находится среди её буферов, в том числе в пулах по сотни мегабайт. Поиск идёт от
  буферов, найденных раньше, поэтому при повторном открытии окна стекло есть сразу.
- **Повторный запуск игры больше не зависает.** Буферы вышедшей игры стекло отпускает: пока окно спрятано и как только
  буфер ушёл с экрана.
- Снимок экрана больше не гасит стекло в кадре.
- Размытие больше не берётся из-под соседнего окна. Когда открыты два окна (Ryzhand слева, панель меню HOME
  или оверлей справа), а своё окно ещё не вышло на экран или спрятано, стекло ждёт его с прежним размытием, а не размывает фон
  под соседом.
- Тяжёлым играм — экономия: файл `config/ryazhahand/glass_economy.flag` ограничивает захват фона до 30 раз в секунду в
  меню HOME и до 10 и 5 раз в игре.
- В комплекте — nx-ovlloader 2.0.4-deko3d с пулом Applet и доступом к регистрам дисплея: без них стеклу негде взять
  кадр. Он основан на апстриме 2.0.4: куча оверлеев по умолчанию — 6 МБ на HOS 23.0.0 и новее, 4 МБ на HOS 21–22;
  размер, выбранный в меню, главнее.

### Перенос Ultrahand 2.5.4–2.6.3
- Пресеты обоев и анимированные обои `.uaw`.
- Страница инструментов, перестроенные настройки оформления.
- Отдельная вибрация кнопок и касаний.
- Уведомления в стиле Switch 2.
- Звуки удержания и главного меню настроек.
- Исправления апстрима этих версий.

### Окна оверлеев
- Окно оверлея перетаскивается за шапку к левому или правому краю экрана; сторона запоминается.
- Рамка выбора пункта не наезжает на подписи и черты соседних блоков.

### Управление
- Классический темп навигации Ryzhand: повтор 340 мс, ползунки 300 мс, плавная прокрутка. Стик — по шагу, звук на каждый
  шаг.
- Русский перевод для INI Entry, Input, Hold Time и свободной памяти.

### Исправлено
- Игры больше не падают при старте в `nn::apm` при открытых окнах: сессия apm не держится открытой.
- Загрузчик больше не падает при закрытии оверлея.
- Перед перезагрузкой и выключением окна заканчивают работу с картой памяти.
- Версии libryazhahand и пакетов в списках снова отображаются и переключаются правильно.
- Переключатели с обратной логикой (показ пакетов, руководства, скрытых и неподдерживаемых пунктов, удаления) после
  нажатия подсвечивались наоборот: выключенный — как включённый. Цвет теперь всегда по положению переключателя.

### Убрано
- Эффект воды и песка в фоне — вместе с датчиком движения и ручкой «Вода и песок в фоне».

### Сборка и выпуск
- Релиз собирается только из закреплённых версий:
  - образ devkitA64 — по sha256;
  - libnx — switchbrew master `feebd026`;
  - действия GitHub — по коммитам;
  - libryazhahand, nx-ovlloader и ассеты апстрима — по коммитам подмодулей.
- Синхронизация подмодулей — только вручную. Скачивание «последних» компонентов при сборке убрано.
- **Одна сборка для Atmosphère 1.11.2 и 1.12.1–1.12.3.** Меню — homebrew на libnx, загрузчик и Ryazha-LED —
  сисмодули на libnx: от версии Atmosphère они не зависят, отдельные сборки не нужны.

### В разработке
- Отклик на Switch Lite: у Lite нет вибрации, поэтому отклик кнопок и касаний будет звучать щелчком из динамиков
  консоли. Выйдет в одной из следующих версий.

Распакуйте `sdout.zip` в корень SD-карты с заменой файлов и полностью перезагрузите консоль.

---

**EN:** Live GPU-blurred background (deko3d) for the menu and compatible overlays: the backdrop follows every new
frame of the game or the HOME menu up to the display rate. The "GPU blur" strength slider (Off · 1–8) switches live. In-game
glass finds the game's buffers quickly and releases them, so a second game launch no longer hangs. A screenshot no
longer drops the glass, and with two windows open the glass no longer blurs what lies under the neighbouring window. `config/ryazhahand/glass_economy.flag` limits captures for heavy games. Bundled nx-ovlloader 2.0.4-deko3d
(upstream 2.0.4 heap defaults: 6 MB on HOS 23.0.0+, 4 MB on 21–22) runs in the Applet pool with display access. Ultrahand 2.5.4–2.6.3 ported: wallpaper presets and animated `.uaw` wallpapers,
tools page, theme settings, separate button and touch haptics, Switch 2 style notifications, hold and main-settings
sounds. Overlay windows can be dragged by the header to the left or right edge. Classic Ryzhand navigation timing.
Fixed: game crashes in `nn::apm` with windows open, a loader crash on overlay close, SD access at reboot and power-off,
version toggles in lists, inverted settings toggles that lit up when off. Removed: the background water and sand effect with its motion sensor code. The release is built
only from pinned versions (devkitA64 image by digest, libnx `feebd026`, actions and submodules by commit); one build
covers Atmosphère 1.11.2 and 1.12.1–1.12.3. In development: speaker click feedback on Switch Lite, which has no rumble.

## [v2.5.1] — 2026-10-04

### Добавлено
- Краткие описания на обзорных страницах настроек (управление, язык, системные
  инструменты, оформление) — на всех 14 языках. Скрипт
  `scripts/fill_translations.py` заполняет такие строки сразу во всех переводах.
- `payloads/ryzhand_updater.bin` входит в SD-бандл — обновление запускается из оверлея.

### Исправлено
- **Сборка на любом libnx:** языковые записи NACP переехали в `lang_data`, из-за
  чего чтение названий и версий оверлеев перестало компилироваться. Теперь код
  работает и с новым libnx, и с прежним (в контейнере CI он старее).
- Запуск дефолтного звукового пака.
- Загрузчики больше не меняют рабочий каталог глобально.

### Изменено
- **Ryazha-LED:** восстановлены автономные hidsys-паттерны, стабилизировано
  управление затуханием, убраны лишние HID-обновления; сборка падает, если
  sysmodule не собрался.
- **Миграция на Ryzhand завершена:** vendor-сабмодуль переименован в
  `ryazhahand-upstream`, ребрендинг доведён до конца.
- **SD-бандл и релизные ассеты объединены:** в релиз идёт только `sdout.zip`, его
  полнота проверяется (`scripts/package_sdout.sh`), сборка nx-ovlloader обязательна.
- **Комбинации клавиш:** конфиг консолидирован, детект Switch Lite повторяется при
  неудаче.
- **libryazhahand** обновлён до `9a75b98`: подвижные полноэкранные виджеты,
  компактные описания в списках, восстановление настройки npad после перезапуска
  HID, терпимость к отсутствию loader-info вне nx-ovlloader, акцентная кромка и
  глиф батареи в рамке оверлея.
- **Сборка:** make-jobserver передаётся во вложенные скрипты, параллельность
  ограничена верхним уровнем.

### Убрано
- Неиспользуемые хелперы оверлея, LED pulse API, мёртвый код обновления и устаревшие
  комментарии навигации.

### Релизный конвейер
- Ужесточена проверка release-workflow и защита от параллельных запусков обновления
  HB App Store.

---

**EN:** Compact descriptions on the settings overview pages in all 14 languages (plus
a script that fills such strings across every translation); updater payload shipped in
the SD bundle; build fixed for the new libnx (`NacpStruct` moved to `lang_data`);
Ryazha-LED autonomous hidsys patterns restored with steadier fade control; Ryzhand
rebrand completed (vendor submodule renamed); SD bundle and release assets unified
around a verified `sdout.zip`; key-combo config consolidated with retried Switch Lite
detection; libryazhahand bumped to `9a75b98`; dead code removed.

---

## [v2.4.0] — 2026-07-24

### Добавлено
- Поддержка контроллеров в стиле **GameCube** (NpadGc) в конфигурации пада оверлея.

### Изменено
- **Звуки:** единый дефолтный пак `default.zip`, убран дублирующийся пункт выбора и
  служебная папка `.sounds` — звук работает из коробки, меню чище.
- **libryazhahand:** синхронизация с upstream libryazhahand (856ddbd) с
  camelCase-правилом переименований (исправляет #12 библиотеки); отключён фоновый
  PSC-поллер сна — меньше лишних сервисных вызовов, совместимость с RCU-стеком.
- **vendor/ryazhahand-upstream** обновлён до v2.5.3.

### Релизный конвейер
- Релиз теперь запускается бампом `RELEASE.ini` + записью в changelog (тег создаётся
  автоматически); ручной путь через тег/workflow_dispatch сохранён.

---

**EN:** GameCube-style controller support (NpadGc); unified default sound pack
(cleaner menu, works out of the box); libryazhahand synced with upstream libryazhahand
(camelCase rename rule, background PSC sleep poller disabled); vendored
ryazhahand-upstream bumped to v2.5.3; release pipeline can now be triggered by a
RELEASE.ini bump — tag is created automatically.


## [v2.3.0]

### Добавлено
- **Ryazha-LED** — единый модуль управления подсветкой (`source/ryazha_led/`),
  объединивший прежние liteswitch-led и sys-notif-LED. Один конфиг
  `config/ryazhahand/led.ini`, авто-детект железа (Switch Lite / Joy-Con / OLED),
  единый sysmodule с title id `0100000000000ED1`. Подробности — `docs/RYAZHA_LED.md`.
- Звуковые пакеты (WAV из ZIP в `config/ryazhahand/sounds/`).
- PNG-обои (`config/ryazhahand/wallpaper.png`, декод libpng на лету).
- Релизный `sdout.zip` — SD-card-ready бандл с ассетами, языками и nx-ovlloader.

### Исправлено
- LED не включался после загрузки консоли (убрано гашение в `__appExit`,
  повышенный retry).
- Режим OnPress теперь корректно гаснет; LED восстанавливается после boot.
- Аудио: pre-warm на старте действительно применяется; убран лишний
  `reloadSoundCacheNow` (лаг звука).
- Зависание при shutdown; корректный переход Overlays <-> Packages.

### Изменено
- Ребрендинг на аккаунт **Dimasick-git** (репозитории, ссылки, атрибуция).
- libtesla заменён на форк **libryazhahand**; nx-ovlloader подключён сабмодулем.

## [v2.2.x]

- Базовая ветка (ppkantorski): файловые операции на SD,
  HTTPS-загрузка, правка `.ini`, hex/IPS/pchtxt патчи, запуск сторонних `.ovl`.
