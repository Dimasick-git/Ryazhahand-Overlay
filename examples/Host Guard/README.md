# Host Guard

Пакет **Host Guard** включает и отключает блокировку сетевых адресов телеметрии путём копирования и удаления файлов правил в `/atmosphere/hosts/`.

## Доступные переключатели (`package.ini`)

- **`[emuMMC Blocking]`** (`;mode=toggle`) — копирует `emummc.txt` в `/atmosphere/hosts/` или удаляет его.
- **`[sysMMC Blocking]`** (`;mode=toggle`) — копирует `sysmmc.txt` в `/atmosphere/hosts/` или удаляет его.

## Установка и использование

1. Скопируйте папку `Host Guard/` целиком на SD-карту в `/switch/.packages/Host Guard/`.
2. Откройте меню Ryzhand → **Пакеты** → **Host Guard**.
3. Переключите нужный профиль (`emuMMC` или `sysMMC`).

---
Автор (Ryzha-адаптация): **Dimasick-git**
