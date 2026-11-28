# OC Toolkit (только Mariko) — *устарел*

> [!CAUTION]
> Пакет устарел (для разгона и настройки таймингов рекомендуется использовать актуальные инструменты вроде [**RCU**](https://github.com/Dimasick-git/RCU)). Неверные параметры напряжений и частот могут привести к сбоям или потере стабильности консоли.

Пакет **OC Toolkit** демонстрирует модификацию бинарного файла `/atmosphere/kips/loader.kip` с помощью hex-команд и источников данных `list_source` / `json_file_source`.

## Основные разделы (`package.ini`)

- **CPU**: андервольт (`[*Undervolt Mode?CPU]`), таблица GPU UV3, настройка Core 1 и EMC DVB.
- **RAM**: выбор частоты (`ram_freqs.json`), `Vddq` (`ram_vddq.json`), `Vdd2` (`ram_vdd2.json`), тайминги DRAM (`ram_dram_timing.json`).
- **Профили**: `[Backup]` и `[Restore]` для сохранения и восстановления `/atmosphere/kips/loader.kip` по слотам.

## Установка

1. Скопируйте папку `OC Toolkit/` на SD-карту в `/switch/.packages/OC Toolkit/`.
2. Откройте пакет в меню **Пакеты** в Ryzhand.
3. После внесения изменений перезагрузите консоль.

Совместимость: Ryzhand / базовые пакеты v1.3.6+.

---
Автор (Ryzha-адаптация): **Dimasick-git**
