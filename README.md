# 12-ЫЙ РЭЙСИНГ — зимняя коллекция 2026

Тёмный монохромный лендинг уличной марки «12-ЫЙ РЭЙСИНГ»: двор, гаражи, ночная парковка, тонированная 2112. Чистая статика — HTML, CSS и один JS-файл, без сборки и зависимостей.

- **Живая версия (GitHub Pages):** https://vadimdolgik.github.io/racing12/
- **Репозиторий:** https://github.com/VadimDolgik/racing12

## Как открыть локально

Из-за шрифтов и путей к картинкам лучше запускать через локальный сервер, а не открывать `index.html` двойным кликом:

```powershell
python -m http.server 8000
# затем открыть http://localhost:8000
```

## Что есть на странице

| Блок | Что внутри |
| --- | --- |
| Шапка (fixed) | Логотип, меню «Манифест / Коллекция / Гараж / Лукбук» со скроллспаем, кнопка корзины со счётчиком, мобильное меню-бургер |
| Hero | Большой логотип, слоганы «ДВОР ЗНАЕТ СВОИХ» / «ЕДЕМ ПО СВОЕЙ ПОЛОСЕ», мигающий свет фар, пробегающая серая полоса, параллакс фона |
| Манифест | Текст о марке и коллаж из трёх «полароидов» |
| Коллекция | 12 товаров, фильтр по категориям без перезагрузки (табы работают с клавиатуры), выбор размера, добавление в корзину |
| Гараж | Фото гаража с OSD-разметкой, правила гаража, цитата «12-ЫЙ РЭЙСИНГ — ТВОЯ ПОЛОСА» |
| Лукбук | Горизонтальный слайдер (4 образа): стрелки, свайп/трекпад, стрелки клавиатуры, счётчик и прогресс-бар |
| Двор говорит | Отзывы «своих» и чёрно-белые «скрины» переписок |
| Подвал | Слоган «ТВОЯ ПОЛОСА», подписка на письма, разделы, соцсети, доставка/возврат |
| Корзина | Шторка справа: товары, количество, итог, оформление заказа, экран успеха |

## Структура проекта

```
index.html               разметка, SVG-спрайт, SEO/OG-мета, JSON-LD
css/styles.css           все стили, палитра, шрифты и переменные картинок
js/main.js               товары, фильтр, корзина, оформление, слайдер, меню, анимации
assets/fonts/*.woff2     локальные шрифты (Russo One, Oswald, JetBrains Mono), кириллица + латиница
assets/img/*.jpg         обработанные фото 2112 и обложка для соцсетей
assets/img/*.svg         заглушки товаров и лукбука (сгенерированы скриптом)
assets/favicon.svg       иконка
assets/_src/lada-*.jpg   исходники CC0-фото Lada 2112 (нужны для tools/process_photos.py)
tools/make_placeholders.py  генератор SVG-заглушек (Python + Pillow, без зависимостей от сайта)
tools/process_photos.py     перевод исходных фото 2112 в ч/б и кадрирование (Python + Pillow)
```

## Как заменить заглушки на настоящие фото

Все фоновые картинки выведены в CSS-переменные в начале `css/styles.css` (блок «Изображения» в `:root`). Ничего в HTML и JS менять не нужно: положите свой файл в `assets/img/` и поправьте путь в нужной переменной (пути — относительно `css/styles.css`).

| Переменная | Где используется | Сейчас | Рекомендации |
| --- | --- | --- | --- |
| `--img-hero` | Фон hero | `hero-2112.jpg` | 1600×900 (16:9), тёмный кадр, машина лучше справа — слева остаётся место под заголовок |
| `--img-garage` | Фото в блоке «Гараж» | `garage.jpg` | 1000×1250 (4:5), вертикальный кадр |
| `--img-manifest-1` | Главный «полароид» в манифесте | `manifest-1.jpg` | 880×1100 (4:5) |
| `--img-look-1` … `--img-look-4` | Слайды лукбука | `look-1.svg` … `look-4.svg` | 800×1000 (4:5), ч/б или с последующей обработкой в ч/б |
| `--img-product-*` (12 штук) | Карточки товаров, миниатюры в корзине и на оформлении | `product-*.svg` | 800×1000 (4:5); соответствие «переменная → товар» — в таблице ниже |

Соответствие товаров и переменных (ID товара совпадает с `data-id` карточки и ключом в `localStorage`):

| ID | Товар | Переменная | Файл сейчас |
| --- | --- | --- | --- |
| `suit-dvor` | Костюм «Двор» | `--img-product-suit-dvor` | `product-suit-dvor.svg` |
| `suit-2112` | Костюм «2112» | `--img-product-suit-2112` | `product-suit-2112.svg` |
| `suit-garage` | Костюм «Гараж» | `--img-product-suit-garage` | `product-suit-garage.svg` |
| `puffer-noch` | Пуховик «Ночь» | `--img-product-puffer-noch` | `product-puffer-noch.svg` |
| `puffer-dym` | Пуховик «Дым» | `--img-product-puffer-dym` | `product-puffer-dym.svg` |
| `puffer-beton` | Пуховик «Бетон» | `--img-product-puffer-beton` | `product-puffer-beton.svg` |
| `bandana-dvor` | Бандана «Двор» | `--img-product-bandana-dvor` | `product-bandana-dvor.svg` |
| `beanie-racing` | Шапка «Рэйсинг» | `--img-product-beanie-racing` | `product-beanie.svg` |
| `bandana-2112` | Бандана «2112» | `--img-product-bandana-2112` | `product-bandana-2112.svg` |
| `belt-12` | Ремень «12» | `--img-product-belt-12` | `product-belt-12.svg` |
| `gloves-zima` | Перчатки «Зима» | `--img-product-gloves-zima` | `product-gloves.svg` |
| `belt-garage` | Ремень «Гараж» | `--img-product-belt-garage` | `product-belt-garage.svg` |

Например, вместо заглушки костюма «Двор»:

```css
--img-product-suit-dvor: url("../assets/img/product-suit-dvor.jpg");
```

Картинки выводятся как `background-size: cover` с `background-position: center`, поэтому достаточно пропорций 4:5 (для hero — 16:9). Для скорости сжимайте JPEG до 150–250 КБ (для товаров хватит 800×1000, для hero — 1600×900). Для соцсетей отдельно обновите `assets/img/og-cover.jpg` (1200×630) и абсолютный путь в `<meta property="og:image">` в `index.html`.

## Как поменять товары, цены и тексты

- Товары лежат в массиве `products` в `js/main.js`: `id`, `name`, `price`, `category` (`suits`, `puffers`, `headwear`, `accessories`), `desc`, `sizes`, `badge`, `badgeOutline`, `imgVar`, `aria`.
- Карточки, счётчики в табах и счётчик «Показано N / 12» строятся из этого массива автоматически.
- Порог бесплатной доставки «от 10 000 ₽» и остальные тексты — в `index.html`.
- Цвета и шрифты — в `:root` в начале `css/styles.css`.

## Корзина, оформление и подписка

- Корзина хранится в `localStorage` под ключом `racing12_cart_v1` (`[{ id, size, qty }]`).
- **Оформление заказа и подписка на письма — демо, без бэкенда.** Заявка никуда не отправляется: после проверки полей показывается номер вида «Заявка #12-0000», корзина очищается; email подписки просто проверяется на формат.
- Чтобы подключить реальную отправку, замените обработчики `submit` у `#checkout-form` и `#subscribe-form` в `js/main.js` на запрос к вашему API.

## Доступность и производительность

- Семантическая разметка, `skip-link`, `aria-label` у иконочных кнопок, `aria-selected` у табов, `role="img"` с описанием у карточек, ловушка фокуса в корзине, закрытие по `Esc`, видимый `:focus-visible`.
- Полностью поддерживается `prefers-reduced-motion`: отключаются параллакс, зерно, мигание, вибрация карточек и плавные переходы.
- Шрифты локальные (6 файлов woff2, ~91 КБ), без внешних запросов; изображения — с `loading="lazy"` / `preload` для hero.
- Мобильная вёрстка — mobile-first, ломаные точки от 390 до 1360 px.

## Деплой на GitHub Pages

Сайт — обычная статика, поэтому публикуется из корня ветки `main` без сборки (в корне лежит `.nojekyll`).

```powershell
git add -A
git commit -m "Update site"
git push origin main
```

Через 1–2 минуты изменения появятся на https://vadimdolgik.github.io/racing12/. Если Pages не пересобрались сами: **Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)` → Save**.

## Кредиты и оговорки

- Фото Lada 2112: Wikimedia Commons, файлы [File:2005 Lada 21121 dark blue rear.jpg](https://commons.wikimedia.org/wiki/File:2005_Lada_21121_dark_blue_rear.jpg) и [File:2005 Lada 21121 dark blue front.jpg](https://commons.wikimedia.org/wiki/File:2005_Lada_21121_dark_blue_front.jpg), автор Throwawayacc222, лицензия CC0 (public domain). Из них собраны `hero-2112.jpg`, `garage.jpg`, `manifest-1.jpg` и `og-cover.jpg`; номер «2112» на кадре — нарисованный.
- Иллюстрации товаров и лукбука — авторские SVG-заглушки, сгенерированные `tools/make_placeholders.py`; их стоит заменить настоящими фотосессиями.
- Шрифты: Russo One, Oswald, JetBrains Mono — SIL Open Font License 1.1.
- Ссылки на Telegram, VK и Instagram ведут на главные страницы сервисов — это заглушки, замените на свои аккаунты в `index.html` (шапка мобильного меню и подвал).
- Бренд, товары, отзывы и переписки вымышлены и сделаны для демонстрации концепта.
