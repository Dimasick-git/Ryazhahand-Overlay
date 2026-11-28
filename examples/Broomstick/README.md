# Broomstick *(устарел с v1.3.9+)*

Пакет **Broomstick** позволяет быстро скрывать (переносить в `.offload/`) и возвращать обратно установленные `.ovl`-оверлеи и `.ini`-пакеты.

## Доступные команды (`package.ini`)

- **`[*Toggle Overlay]`** (`;mode=toggle`) — перемещает `.ovl`-файлы из `/switch/.overlays/` в `/switch/.overlays/.offload/` и обратно (не затрагивает `ovlmenu.ovl`).
- **`[*Toggle Package]`** (`;mode=toggle`) — перемещает папки пакетов из `/switch/.packages/` в `/switch/.packages/.offload/` и обратно (не затрагивает сам `Broomstick/`).

## Установка

1. Скопируйте папку `Broomstick/` на SD-карту в `/switch/.packages/Broomstick/`.
2. При необходимости отредактируйте команды в `package.ini`.
3. Откройте пакет в меню **Пакеты** в Ryzhand.

> [!NOTE]
> Перемещение активных оверлеев и пакетов в `.offload/` скрывает их из меню до обратного переключения.

---
Автор (Ryzha-адаптация): **Dimasick-git**
