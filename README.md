# bootscreennx-nx

Бутлого для hekate в стиле старого BIOS. Приложение для Switch само читает с консоли модель,
версию прошивки, размер внутренней памяти и SD, версию Atmosphère и тип emuMMC — и рисует
экран, который hekate показывает при загрузке. Результат пишется в `sd:/bootloader/bootlogo.bmp`.

![preview](preview.png)

## Установка

1. Скачай `bootscreennx.nro` из **Releases** (или собери сам — см. ниже).
2. Положи в `sd:/switch/bootscreennx/bootscreennx.nro`.
3. Запусти из hbmenu (лучше из emuMMC — тогда прочитается прошивка именно emuMMC).
4. Нажми **A**. Старый `bootlogo.bmp` один раз сохранится как `bootlogo.bmp.bak`, новый
   запишется на его место.
5. Перезагрузи консоль — hekate покажет новый экран.

После обновления прошивки просто запусти приложение ещё раз. Если картинка не показывается —
верни `bootlogo.bmp.bak` на место `bootlogo.bmp`.

## Чтобы логотип было видно

hekate держит `bootlogo.bmp` на экране ровно столько, сколько ждёт в `bootwait` секунд. Если
стоит 0 — логотип отключается совсем, если автозапуск не настроен — сначала будет меню hekate.

В hekate (Nyx):

1. **Options → Auto Boot** → выбери пункт с emuMMC (обычно `Atmosphere (emuMMC)` / `Atmo EMU`),
   затем **Save Options**. Меню hekate при загрузке больше не показывается.
2. **Options → Boot time delay** → поставь **3** (можно больше, максимум 20), **Save Options**.
   Столько секунд будет висеть логотип, потом начнётся автозапуск.
3. Если понадобилось меню — держи **VOL-** с момента инжекта, hekate его откроет.

То же самое руками в `sd:/bootloader/hekate_ipl.ini`:

```ini
[config]
autoboot=1        # номер пункта из меню Launch (id=...), 0 = выключить автозапуск
bootwait=3        # секунды показа бутлого; 0 = логотип не показывается вообще
```

`autoboot` — это номер пункта, а не «emuMMC». Чтобы автозапуск шёл именно в виртуальную систему,
в самом пункте должно быть `emummcforce=1` (или `emummc_force_disable=1` для sysMMC).

## Настройки

При первом запуске создаётся `sd:/config/bootscreennx/config.ini` с подсказками: cfw, год,
логотип справа, строка «Hold VOL DOWN...», свои строки `line1`…`line4`, серийный номер,
выходной файл. Всё, что можно, определяется автоматически; `firmware`, `emmc`, `sd` нужны
только если автоопределение ошиблось.

**Только латиница.** Текст рисуется шрифтом CP437, кириллица в конфиге превратится в мусор.

## Сборка

Нужен [devkitPro](https://devkitpro.org/wiki/Getting_Started) с `switch-dev`:

    make
    make clean

Если не хочется ставить devkitPro — форкни репозиторий, GitHub Actions соберёт `.nro` сам
(вкладка Actions → последний запуск → Artifacts).

## Тесты (по желанию)

    make -f Makefile.host test      # нужны gcc, python3 и playwright + chromium

`src/` — чистый C (рендер, BMP, конфиг), `nx/main.c` — часть на libnx. `tools/gen_assets.py`
пересобирает `font437.h` и `sprites.h` из шрифта и `symbols.png`.

## Credits

- Шрифт Perfect DOS VGA 437 — VileR, [int10h.org](https://int10h.org/oldschool-pc-fonts/), CC BY-SA 4.0.
- Экран и логотипы — старый BIOS и сайт bootscreennx.
- hekate и Atmosphère — их авторам.

Фан-проект, не связан с Nintendo и EPA. Используй на свой страх и риск.
