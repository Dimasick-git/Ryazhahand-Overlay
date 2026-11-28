# Easy Installer

Пакет **Easy Installer** автоматизирует загрузку и установку сторонних оверлеев, пакетов и аудиоподборок из JSON-каталогов и GitHub Releases.

## Содержимое

- `package.ini` — команды установки (`[*Install Overlay]`, `[*Install Package]`, `[*Install Music]`, `[*Install Others]`)
- `overlays.json` — список оверлеев и релизов на GitHub
- `packages.json` — список `.ini`-пакетов
- `music.json` — каталог аудиоархивов

## Установка

1. При необходимости дополните `overlays.json`, `packages.json`, `music.json` или `package.ini`.
2. Скопируйте папку `Easy Installer/` на SD-карту в `/switch/.packages/Easy Installer/`.
3. Запустите нужный пункт в меню **Пакеты** в Ryzhand (требуется подключение к интернету).

---
Автор (Ryzha-адаптация): **Dimasick-git**
