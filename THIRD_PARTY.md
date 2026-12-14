# Сторонний код и ассеты

Проект — C-порт веб-генератора bootscreennx. Ниже перечислено, что откуда взято и под какой
лицензией распространяется.

## bootscreennx — MIT

- https://github.com/KnivezOfficial/bootscreennx (основа этого порта)
- Авторы: Sebastián Contreras, Harry Peach. Copyright (c) 2019.
- Цепочка: [sebascontre/bootscreen3ds](https://github.com/sebascontre/bootscreen3ds) →
  [HarryPeach/bootscreennx](https://github.com/HarryPeach/bootscreennx) →
  [D3fau4/bootscreennx](https://github.com/D3fau4/bootscreennx) →
  [KnivezOfficial/bootscreennx](https://github.com/KnivezOfficial/bootscreennx).

Что взято:

- `src/render.c`, `src/render.h` — перевод `assets/js/core.js` с JS на C: те же координаты,
  размеры экрана 1280×720, шрифт CP437 9×16, порядок отрисовки строк и логотипов.
- `src/sprites.h` — растровая копия `assets/img/symbols.png` (энергозвёзды и логотипы CFW).
- Пресеты CFW и тексты экрана (`src/render.c`).
- `test/reference/**` — файлы апстрима как есть (index.html, core.js, css, шрифт, jquery) —
  используются только для пиксельных тестов и в сборку `.nro` не попадают.

## Perfect DOS VGA 437 — CC BY-SA 4.0

- Автор: VileR, https://int10h.org/oldschool-pc-fonts/
- `src/font437.h` — производное от шрифта (растр глифов).
- `test/reference/assets/font/*` — файлы шрифта из апстрима.
- Условия лицензии: указывать автора и распространять производные работы под той же лицензией.

## jQuery — MIT

- `test/reference/assets/js/jquery.min.js`, только для тестов.

## Прочее

- hekate и Atmosphère — их авторам; логотипы принадлежат соответствующим проектам.
- Экран и оформление воспроизводят старый BIOS / заставку hekate и не связаны с Nintendo и EPA.
