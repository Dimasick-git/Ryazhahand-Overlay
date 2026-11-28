# Mod Master *(устарел)*

Пакет **Mod Master** позволяет включать и отключать `exeFS`-патчи, content-моды (LayeredFS) и моды соотношения сторон `21:9` прямо из меню Ryzhand.

## Команды (`package.ini`)

- **`[*exeFS Patches]`** (`;mode=toggle`) — перемещает папки патчей между `/atmosphere/exefs_patches/` и `/atmosphere/exefs_patches/.offload/`.
- **`[*Contents Mods]`** (`;mode=toggle`) — синхронизирует content-моды из `/switch/.packages/Mod Master/<GAME>/<MOD>/<ID>/` в `/atmosphere/contents/` и перемещает активные наборы в `.onload/`.
- **`[Enable 21:9 Mods]` / `[Disable 21:9 Mods]`** — быстрое переключение пресетов `21:9` для TOTK.

## Установка

1. Разместите свои моды по структуре `/switch/.packages/Mod Master/<GAME>/<MOD>/<ID>/...`.
2. Скопируйте папку `Mod Master/` на SD-карту в `/switch/.packages/Mod Master/`.
3. Запускайте переключатели из раздела **Пакеты** в Ryzhand.

---
Автор (Ryzha-адаптация): **Dimasick-git**
