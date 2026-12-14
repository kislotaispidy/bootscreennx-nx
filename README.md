# bootscreen-vga-hekate

Генератор `sd:/bootloader/bootlogo.bmp` для hekate в стиле старого BIOS. Читает модель, прошивку, память, SD, версию Atmosphère и emuMMC прямо с консоли.

![preview](preview.png)

## Установка

1. Скачай `bootscreen-vga-hekate.nro` из **Releases**.
2. Положи в `sd:/switch/bootscreen-vga-hekate/bootscreen-vga-hekate.nro`.
3. Запусти из hbmenu (из emuMMC, если нужна версия прошивки emuMMC) и нажми **A**. Старый `bootlogo.bmp` один раз сохранится в `bootlogo.bmp.bak`.

Чтобы hekate показывал логотип, в **Options** включи **Auto Boot** и поставь **Boot time delay** (например, `3` сек).

## Настройки

При первом запуске создаётся `sd:/config/bootscreen-vga-hekate/config.ini` (только латиница).

## Сборка

Нужен [devkitPro](https://devkitpro.org/wiki/Getting_Started) (`switch-dev`): `make` / `make clean`.

---

C-порт [bootscreennx](https://github.com/KnivezOfficial/bootscreennx) (MIT). Сторонние компоненты и лицензии — в [THIRD_PARTY.md](THIRD_PARTY.md).
