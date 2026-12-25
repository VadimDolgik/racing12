/* ==========================================================================
   12-ЫЙ РЭЙСИНГ — логика лендинга
   Без библиотек и сборки. Товары, фильтр, корзина (localStorage), оформление
   (демо), лукбук-слайдер, меню, анимации появления, параллакс, скроллспай.
   ========================================================================== */
(function () {
  'use strict';

  var doc = document;
  var $ = function (selector, ctx) { return (ctx || doc).querySelector(selector); };
  var $$ = function (selector, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(selector)); };

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var CART_KEY = 'racing12_cart_v1';

  /* ------------------------------------------------------------------------
     ТОВАРЫ
     Чтобы поменять картинку товара — см. переменные --img-product-* в CSS.
     ------------------------------------------------------------------------ */
  var products = [
    {
      id: 'suit-dvor', index: 1, name: 'Костюм «Двор»', category: 'suits', price: 7900,
      desc: 'Худи на молнии и штаны с лампасами. Плотный футер, светоотражатели и принт 12 на груди.',
      sizes: ['S', 'M', 'L', 'XL', 'XXL'], badge: 'Хит двора', badgeOutline: false,
      imgVar: '--img-product-suit-dvor',
      aria: 'Костюм «Двор»: тёмное худи на молнии с принтом 12 и штаны с лампасами'
    },
    {
      id: 'suit-2112', index: 2, name: 'Костюм «2112»', category: 'suits', price: 8500,
      desc: 'Тот самый костюм с большой спиной: 12 во всю спину, чек-флаг на рукаве и номер 2112.',
      sizes: ['S', 'M', 'L', 'XL', 'XXL'], badge: 'Чек-флаг', badgeOutline: true,
      imgVar: '--img-product-suit-2112',
      aria: 'Костюм «2112»: худи со спины с большим принтом 12 и штаны с шевроном'
    },
    {
      id: 'suit-garage', index: 3, name: 'Костюм «Гараж»', category: 'suits', price: 8200,
      desc: 'Зипка с капюшоном и прямые штаны. Минимум принтов, максимум карманов — для тех, кто всегда на смене.',
      sizes: ['M', 'L', 'XL', 'XXL'], badge: 'Молния', badgeOutline: true,
      imgVar: '--img-product-suit-garage',
      aria: 'Костюм «Гараж»: зипка с капюшоном и прямыми штанами'
    },
    {
      id: 'puffer-noch', index: 4, name: 'Пуховик «Ночь»', category: 'puffers', price: 12900,
      desc: 'Тяжёлый пуховик с капюшоном, светоотражающей полосой и принтом 12. Для минуса за бортом.',
      sizes: ['M', 'L', 'XL', 'XXL'], badge: 'Тепло до −25', badgeOutline: false,
      imgVar: '--img-product-puffer-noch',
      aria: 'Пуховик «Ночь»: чёрный пуховик с капюшоном, принтом 12 и светоотражающими полосами'
    },
    {
      id: 'puffer-dym', index: 5, name: 'Пуховик «Дым»', category: 'puffers', price: 11500,
      desc: 'Удлинённый пуховик-реглан с вышивкой 2112 и светоотражателями. Тёплый, как салон на прогреве.',
      sizes: ['S', 'M', 'L', 'XL', 'XXL'], badge: 'Удлинённый', badgeOutline: true,
      imgVar: '--img-product-puffer-dym',
      aria: 'Пуховик «Дым»: удлинённый чёрный пуховик с вышивкой 2112'
    },
    {
      id: 'puffer-beton', index: 6, name: 'Пуховик «Бетон»', category: 'puffers', price: 13400,
      desc: 'Самый плотный пуховик коллекции. Спина 12, чек-флаг на рукаве, ветрозащитная планка.',
      sizes: ['L', 'XL', 'XXL'], badge: 'Тяжёлый люкс', badgeOutline: true,
      imgVar: '--img-product-puffer-beton',
      aria: 'Пуховик «Бетон»: плотный чёрный пуховик, вид со спины, принт 12 и чек-флаг на рукаве'
    },
    {
      id: 'bandana-dvor', index: 7, name: 'Бандана «Двор»', category: 'headwear', price: 1900,
      desc: 'Треугольная бандана с трафаретным узором 12 и узлом сбоку. Завязывай как хочешь.',
      sizes: ['ONE SIZE'], badge: 'Хлопок 100%', badgeOutline: true,
      imgVar: '--img-product-bandana-dvor',
      aria: 'Бандана «Двор»: тёмная треугольная бандана с узором из 12'
    },
    {
      id: 'beanie-racing', index: 8, name: 'Шапка «Рэйсинг»', category: 'headwear', price: 2200,
      desc: 'Шапка с двойным отворотом, вышитым 12 и биркой 12R. Держит голову в минус.',
      sizes: ['ONE SIZE'], badge: 'Двойная вязка', badgeOutline: false,
      imgVar: '--img-product-beanie-racing',
      aria: 'Шапка «Рэйсинг»: чёрная вязаная шапка с отворотом, вышивкой 12 и биркой 12R'
    },
    {
      id: 'bandana-2112', index: 9, name: 'Бандана «2112»', category: 'headwear', price: 2100,
      desc: 'Квадратная бандана в горошек с принтом 2112 и ромбовидной рамкой. На голову, шею или на сумку.',
      sizes: ['ONE SIZE'], badge: '70×70 см', badgeOutline: true,
      imgVar: '--img-product-bandana-2112',
      aria: 'Бандана «2112»: квадратная тёмная бандана в горошек с принтом 2112'
    },
    {
      id: 'belt-12', index: 10, name: 'Ремень «12»', category: 'accessories', price: 2500,
      desc: 'Ремень из плотной кожи с массивной пряжкой 12 и металлической отделкой. Тяжёлый, как надо.',
      sizes: ['80–90', '95–105'], badge: 'Пряжка 12', badgeOutline: false,
      imgVar: '--img-product-belt-12',
      aria: 'Ремень «12»: чёрный кожаный ремень с крупной металлической пряжкой 12'
    },
    {
      id: 'gloves-zima', index: 11, name: 'Перчатки «Зима»', category: 'accessories', price: 2300,
      desc: 'Перчатки с флисовой подкладкой, светоотражателем и принтом 12. Чтобы держать руль и своих.',
      sizes: ['M', 'L', 'XL'], badge: 'Утеплённые', badgeOutline: true,
      imgVar: '--img-product-gloves-zima',
      aria: 'Перчатки «Зима»: пара тёмных утеплённых перчаток с принтом 12 и светоотражателем'
    },
    {
      id: 'belt-garage', index: 12, name: 'Ремень «Гараж»', category: 'accessories', price: 2700,
      desc: 'Ремень с тиснением 2112 и графитовой фурнитурой. Для тех, у кого всё по полосе.',
      sizes: ['80–90', '95–105'], badge: 'Тиснение 2112', badgeOutline: true,
      imgVar: '--img-product-belt-garage',
      aria: 'Ремень «Гараж»: чёрный ремень с тиснением 2112 и графитовой пряжкой'
    }
  ];

  var productById = {};
  products.forEach(function (p) { productById[p.id] = p; });

  var priceFormatter;
  try {
    priceFormatter = new Intl.NumberFormat('ru-RU');
  } catch (err) {
    priceFormatter = { format: function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); } };
  }
  function formatPrice(value) { return priceFormatter.format(value) + ' ₽'; }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, function (ch) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
    });
  }

  /* ------------------------------------------------------------------------
     КАТАЛОГ: отрисовка карточек и фильтр по категориям
     ------------------------------------------------------------------------ */
  var catalogPanel = $('#catalog-panel');
  var catalogShown = $('#catalog-shown');
  var tabs = $$('.tab');
  var activeFilter = 'all';

  function cardTemplate(p, order) {
    var sizes = p.sizes.map(function (size, i) {
      return '<label class="size-option">' +
        '<input type="radio" name="size-' + p.id + '" value="' + escapeHTML(size) + '"' + (i === 0 ? ' checked' : '') + '>' +
        '<span>' + escapeHTML(size) + '</span>' +
        '</label>';
    }).join('');

    return '<article class="product-card" data-category="' + p.category + '" data-id="' + p.id + '"' +
      ' style="--card-image: var(' + p.imgVar + '); --delay: ' + (order * 45) + 'ms">' +
      '<div class="product-card__inner">' +
        '<div class="product-card__media" role="img" aria-label="' + escapeHTML(p.aria) + '">' +
          '<span class="product-card__badge' + (p.badgeOutline ? ' product-card__badge--outline' : '') + '">' + escapeHTML(p.badge) + '</span>' +
          '<span class="product-card__index" aria-hidden="true">' + pad2(p.index) + ' / ' + pad2(products.length) + '</span>' +
        '</div>' +
        '<div class="product-card__body">' +
          '<div class="product-card__head">' +
            '<h3 class="product-card__name">' + escapeHTML(p.name) + '</h3>' +
            '<p class="product-card__price">' + formatPrice(p.price) + '</p>' +
          '</div>' +
          '<p class="product-card__desc">' + escapeHTML(p.desc) + '</p>' +
          '<fieldset class="product-card__sizes">' +
            '<legend>Размер</legend>' +
            '<div class="size-options">' + sizes + '</div>' +
          '</fieldset>' +
          '<button class="product-add" type="button" data-add="' + p.id + '" aria-label="Добавить ' + escapeHTML(p.name) + ' в корзину">' +
            '<span class="product-add__label">В корзину</span>' +
            '<svg class="product-add__icon" aria-hidden="true" focusable="false"><use href="#icon-plus"></use></svg>' +
          '</button>' +
        '</div>' +
      '</div>' +
    '</article>';
  }

  function renderProducts(filter) {
    var list = filter === 'all' ? products : products.filter(function (p) { return p.category === filter; });
    catalogPanel.innerHTML = list.map(cardTemplate).join('');
    catalogShown.textContent = 'Показано ' + list.length + ' / ' + products.length;
  }

  function setFilter(filter, options) {
    var opts = options || {};
    var known = tabs.some(function (tab) { return tab.dataset.filter === filter; });
    if (!known) filter = 'all';
    activeFilter = filter;

    tabs.forEach(function (tab) {
      var active = tab.dataset.filter === filter;
      tab.classList.toggle('is-active', active);
      tab.setAttribute('aria-selected', active ? 'true' : 'false');
      tab.tabIndex = active ? 0 : -1;
      if (active) {
        catalogPanel.setAttribute('aria-labelledby', tab.id);
        if (opts.focusTab) tab.focus();
      }
    });

    renderProducts(filter);
  }

  // Счётчики в табах — из данных, чтобы не разошлись при правках
  tabs.forEach(function (tab) {
    var filter = tab.dataset.filter;
    var count = filter === 'all' ? products.length : products.filter(function (p) { return p.category === filter; }).length;
    var badge = $('.tab__count', tab);
    if (badge) badge.textContent = pad2(count);
  });

  tabs.forEach(function (tab, i) {
    tab.addEventListener('click', function () { setFilter(tab.dataset.filter); });
    tab.addEventListener('keydown', function (event) {
      var next = null;
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown') next = (i + 1) % tabs.length;
      else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') next = (i - 1 + tabs.length) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      if (next === null) return;
      event.preventDefault();
      setFilter(tabs[next].dataset.filter, { focusTab: true });
    });
  });

  setFilter('all');

  /* ------------------------------------------------------------------------
     КОРЗИНА
     ------------------------------------------------------------------------ */
  var cart = loadCart();
  var cartOpenBtn = $('#cart-open');
  var cartCountEl = $('#cart-count');
  var cartDrawer = $('#cart-drawer');
  var cartOverlay = $('#cart-overlay');
  var cartCloseBtn = $('#cart-close');
  var cartEmptyEl = $('#cart-empty');
  var cartEmptyBtn = $('#cart-empty-btn');
  var cartListEl = $('#cart-list');
  var cartFootEl = $('#cart-foot');
  var cartTotalEl = $('#cart-total');
  var checkoutOpenBtn = $('#checkout-open');
  var viewCart = $('#cart-view-cart');
  var viewCheckout = $('#cart-view-checkout');
  var viewSuccess = $('#cart-view-success');
  var checkoutForm = $('#checkout-form');
  var checkoutBackBtn = $('#checkout-back');
  var checkoutTotalEl = $('#checkout-total');
  var checkoutSubmitBtn = $('#checkout-submit');
  var checkoutStatus = $('#checkout-status');
  var checkoutName = $('#checkout-name');
  var checkoutContact = $('#checkout-contact');
  var checkoutNameError = $('#checkout-name-error');
  var checkoutContactError = $('#checkout-contact-error');
  var checkoutDoneBtn = $('#checkout-done');
  var checkoutOrderNum = $('#checkout-order-num');
  var toastEl = $('#toast');

  var drawerOpen = false;
  var lastFocused = null;
  var toastTimer = null;
  var closeDrawerTimer = null;

  function loadCart() {
    var raw;
    try { raw = JSON.parse(window.localStorage.getItem(CART_KEY) || '[]'); } catch (err) { return []; }
    if (!Array.isArray(raw)) return [];
    var result = [];
    raw.forEach(function (item) {
      if (!item || typeof item !== 'object') return;
      var p = productById[item.id];
      if (!p || typeof item.size !== 'string' || p.sizes.indexOf(item.size) === -1) return;
      var qty = Math.round(Number(item.qty));
      if (!isFinite(qty) || qty < 1) return;
      qty = Math.min(99, qty);
      var existing = null;
      for (var i = 0; i < result.length; i++) {
        if (result[i].id === item.id && result[i].size === item.size) { existing = result[i]; break; }
      }
      if (existing) existing.qty = Math.min(99, existing.qty + qty);
      else result.push({ id: item.id, size: item.size, qty: qty });
    });
    return result;
  }

  function saveCart() {
    try { window.localStorage.setItem(CART_KEY, JSON.stringify(cart)); } catch (err) { /* приватный режим — просто без сохранения */ }
  }

  function cartKey(item) { return item.id + '|' + item.size; }
  function cartCount() { return cart.reduce(function (sum, item) { return sum + item.qty; }, 0); }
  function cartTotal() {
    return cart.reduce(function (sum, item) {
      var p = productById[item.id];
      return sum + (p ? p.price * item.qty : 0);
    }, 0);
  }

  function renderCart() {
    var hasItems = cart.length > 0;
    cartEmptyEl.hidden = hasItems;
    cartListEl.hidden = !hasItems;
    cartFootEl.hidden = !hasItems;

    cartListEl.innerHTML = cart.map(function (item) {
      var p = productById[item.id];
      var key = escapeHTML(cartKey(item));
      var label = escapeHTML(p.name + ', размер ' + item.size);
      return '<li class="cart-item" data-key="' + key + '">' +
        '<div class="cart-item__thumb" role="img" aria-label="' + escapeHTML(p.name) + '" style="--cart-thumb: var(' + p.imgVar + ')"></div>' +
        '<div class="cart-item__info">' +
          '<div class="cart-item__top">' +
            '<h3 class="cart-item__name">' + escapeHTML(p.name) + '</h3>' +
            '<button class="cart-item__remove" type="button" data-cart-action="remove" data-key="' + key + '" aria-label="Убрать ' + escapeHTML(p.name) + ' (размер ' + escapeHTML(item.size) + ') из корзины">' +
              '<svg aria-hidden="true" focusable="false"><use href="#icon-close"></use></svg>' +
            '</button>' +
          '</div>' +
          '<p class="cart-item__meta">Размер ' + escapeHTML(item.size) + ' · ' + formatPrice(p.price) + '</p>' +
          '<div class="cart-item__controls">' +
            '<div class="qty" role="group" aria-label="Количество: ' + label + '">' +
              '<button type="button" data-cart-action="dec" data-key="' + key + '" aria-label="Уменьшить количество: ' + label + '">' +
                '<svg aria-hidden="true" focusable="false"><use href="#icon-minus"></use></svg>' +
              '</button>' +
              '<span>' + item.qty + '</span>' +
              '<button type="button" data-cart-action="inc" data-key="' + key + '" aria-label="Увеличить количество: ' + label + '">' +
                '<svg aria-hidden="true" focusable="false"><use href="#icon-plus"></use></svg>' +
              '</button>' +
            '</div>' +
            '<strong class="cart-item__price">' + formatPrice(p.price * item.qty) + '</strong>' +
          '</div>' +
        '</div>' +
      '</li>';
    }).join('');

    var totalText = formatPrice(cartTotal());
    cartTotalEl.textContent = totalText;
    checkoutTotalEl.textContent = totalText;

    var count = cartCount();
    cartCountEl.textContent = String(count);
    cartOpenBtn.setAttribute('aria-label', 'Корзина, товаров: ' + count);
  }

  function bumpCart() {
    cartOpenBtn.classList.remove('is-bumping');
    // перезапуск анимации
    void cartOpenBtn.offsetWidth;
    cartOpenBtn.classList.add('is-bumping');
    window.setTimeout(function () { cartOpenBtn.classList.remove('is-bumping'); }, 500);
  }

  function showToast(message) {
    toastEl.textContent = message;
    toastEl.classList.add('is-visible');
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () { toastEl.classList.remove('is-visible'); }, 2600);
  }

  function addToCart(id, size) {
    var p = productById[id];
    if (!p) return;
    if (p.sizes.indexOf(size) === -1) size = p.sizes[0];
    var found = null;
    cart.forEach(function (item) { if (item.id === id && item.size === size) found = item; });
    if (found) found.qty = Math.min(99, found.qty + 1);
    else cart.push({ id: id, size: size, qty: 1 });
    saveCart();
    renderCart();
    bumpCart();
    showToast(p.name + ' · размер ' + size + ' — в корзине');
  }

  // Делегирование: выбор размера + кнопка «В корзину»
  var addTimers = new WeakMap();

  catalogPanel.addEventListener('click', function (event) {
    var addBtn = event.target.closest('[data-add]');
    if (!addBtn || !catalogPanel.contains(addBtn)) return;
    var id = addBtn.dataset.add;
    var p = productById[id];
    if (!p) return;

    var checked = catalogPanel.querySelector('input[name="size-' + id + '"]:checked');
    var size = checked ? checked.value : p.sizes[0];
    addToCart(id, size);

    var label = $('.product-add__label', addBtn);
    addBtn.classList.add('is-added');
    if (label) label.textContent = 'Добавлено';

    window.clearTimeout(addTimers.get(addBtn));
    addTimers.set(addBtn, window.setTimeout(function () {
      addBtn.classList.remove('is-added');
      if (label) label.textContent = 'В корзину';
    }, 1500));
  });

  // Изменение количества и удаление позиций
  cartListEl.addEventListener('click', function (event) {
    var btn = event.target.closest('[data-cart-action]');
    if (!btn || !cartListEl.contains(btn)) return;
    var key = btn.dataset.key;
    var action = btn.dataset.cartAction;
    var index = -1;
    cart.forEach(function (item, i) { if (cartKey(item) === key) index = i; });
    if (index === -1) return;

    var item = cart[index];
    var p = productById[item.id];
    var removed = false;

    if (action === 'inc') {
      item.qty = Math.min(99, item.qty + 1);
    } else if (action === 'dec') {
      item.qty -= 1;
      if (item.qty <= 0) { cart.splice(index, 1); removed = true; }
    } else if (action === 'remove') {
      cart.splice(index, 1);
      removed = true;
      showToast(p.name + ' — убрали из корзины');
    }

    saveCart();
    renderCart();

    // после перерисовки возвращаем фокус на разумный элемент
    if (!removed) {
      var same = cartListEl.querySelector('[data-cart-action="' + action + '"][data-key="' + escapeHTML(key) + '"]');
      if (same) same.focus();
    } else {
      var next = cartListEl.querySelector('[data-cart-action="remove"]') || cartCloseBtn;
      if (next) next.focus();
    }
  });

  /* ---------- Открытие / закрытие шторки ---------- */
  function focusableInDrawer() {
    var nodes = $$('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])', cartDrawer);
    return nodes.filter(function (el) {
      if (el.hidden) return false;
      if (el.closest('[hidden]')) return false;
      return el.getClientRects().length > 0;
    });
  }

  function showView(name) {
    viewCart.hidden = name !== 'cart';
    viewCheckout.hidden = name !== 'checkout';
    viewSuccess.hidden = name !== 'success';
  }

  function clearCheckoutErrors() {
    checkoutStatus.textContent = '';
    checkoutName.removeAttribute('aria-invalid');
    checkoutContact.removeAttribute('aria-invalid');
    checkoutNameError.textContent = '';
    checkoutContactError.textContent = '';
  }

  function openDrawer(view) {
    window.clearTimeout(closeDrawerTimer);
    lastFocused = doc.activeElement;
    if (view !== 'success') showView(view || 'cart');
    if (view !== 'checkout') clearCheckoutErrors();
    if (view === 'cart' || !view) {
      window.clearTimeout(closeDrawerTimer);
    }
    cartDrawer.hidden = false;
    // принудительный reflow, чтобы transition сработал после снятия hidden
    void cartDrawer.offsetWidth;
    cartDrawer.classList.add('is-open');
    cartOverlay.classList.add('is-open');
    cartOverlay.setAttribute('aria-hidden', 'false');
    doc.body.classList.add('no-scroll');
    drawerOpen = true;

    window.setTimeout(function () {
      if (!drawerOpen) return;
      var target = null;
      if (view === 'checkout') target = checkoutName;
      else if (view === 'success') target = checkoutDoneBtn;
      if (!target) target = focusableInDrawer()[0] || cartCloseBtn;
      if (target) target.focus({ preventScroll: true });
    }, reduceMotion.matches ? 0 : 80);
  }

  function closeDrawer(options) {
    var opts = options || {};
    if (!drawerOpen) return;
    drawerOpen = false;
    cartDrawer.classList.remove('is-open');
    cartOverlay.classList.remove('is-open');
    cartOverlay.setAttribute('aria-hidden', 'true');
    if (!menuOpen) doc.body.classList.remove('no-scroll');

    closeDrawerTimer = window.setTimeout(function () {
      if (drawerOpen) return;
      cartDrawer.hidden = true;
      showView('cart');
      clearCheckoutErrors();
    }, reduceMotion.matches ? 0 : 430);

    if (!opts.noFocus && lastFocused && typeof lastFocused.focus === 'function' && doc.contains(lastFocused) && lastFocused.getClientRects().length) {
      lastFocused.focus({ preventScroll: true });
    }
  }

  cartOpenBtn.addEventListener('click', function () { openDrawer('cart'); });
  cartCloseBtn.addEventListener('click', function () { closeDrawer(); });
  cartOverlay.addEventListener('click', function () { closeDrawer(); });

  cartEmptyBtn.addEventListener('click', function () {
    closeDrawer({ noFocus: true });
    var catalog = $('#catalog');
    window.setTimeout(function () {
      catalog.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
    }, 60);
  });

  checkoutOpenBtn.addEventListener('click', function () {
    if (!cart.length) return;
    clearCheckoutErrors();
    showView('checkout');
    checkoutTotalEl.textContent = formatPrice(cartTotal());
    window.setTimeout(function () {
      if (drawerOpen) checkoutName.focus({ preventScroll: true });
    }, reduceMotion.matches ? 0 : 60);
  });

  checkoutBackBtn.addEventListener('click', function () {
    clearCheckoutErrors();
    showView('cart');
    if (checkoutOpenBtn && !cartFootEl.hidden) checkoutOpenBtn.focus({ preventScroll: true });
    else cartCloseBtn.focus({ preventScroll: true });
  });

  checkoutDoneBtn.addEventListener('click', function () {
    closeDrawer({ noFocus: true });
    var catalog = $('#catalog');
    window.setTimeout(function () {
      catalog.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
      catalogPanel.setAttribute('tabindex', '-1');
      catalogPanel.focus({ preventScroll: true });
    }, reduceMotion.matches ? 0 : 480);
  });

  /* ---------- Оформление заказа (демо) ---------- */
  function setFieldError(input, errorEl, message) {
    input.setAttribute('aria-invalid', 'true');
    errorEl.textContent = message;
  }
  function clearFieldError(input, errorEl) {
    input.removeAttribute('aria-invalid');
    errorEl.textContent = '';
  }

  function isValidContact(raw) {
    var value = raw.trim();
    if (!value) return false;
    if (/^@[A-Za-z0-9_]{4,32}$/.test(value)) return true;
    if (!/^[+\d][\d\s\-()]{8,}$/.test(value)) return false;
    var digits = value.replace(/\D/g, '');
    return digits.length >= 10 && digits.length <= 15;
  }

  function validateCheckout() {
    var valid = true;
    var name = checkoutName.value.trim().replace(/\s+/g, ' ');
    if (name.length < 2) {
      setFieldError(checkoutName, checkoutNameError, 'Напиши имя — хотя бы две буквы.');
      valid = false;
    } else {
      clearFieldError(checkoutName, checkoutNameError);
    }

    if (!isValidContact(checkoutContact.value)) {
      setFieldError(checkoutContact, checkoutContactError, 'Оставь телефон вида +7 900 000-00-00 или ник в Telegram через @.');
      valid = false;
    } else {
      clearFieldError(checkoutContact, checkoutContactError);
    }
    return valid;
  }

  checkoutName.addEventListener('input', function () {
    if (checkoutName.getAttribute('aria-invalid') === 'true') clearFieldError(checkoutName, checkoutNameError);
  });
  checkoutContact.addEventListener('input', function () {
    if (checkoutContact.getAttribute('aria-invalid') === 'true') clearFieldError(checkoutContact, checkoutContactError);
  });

  checkoutForm.addEventListener('submit', function (event) {
    event.preventDefault();
    checkoutStatus.textContent = '';
    if (!cart.length) {
      showView('cart');
      return;
    }
    if (!validateCheckout()) {
      var firstInvalid = checkoutName.getAttribute('aria-invalid') === 'true' ? checkoutName : checkoutContact;
      firstInvalid.focus();
      return;
    }

    var orderNumber = '12-' + String(Math.floor(1000 + Math.random() * 9000));
    checkoutOrderNum.textContent = 'Заявка #' + orderNumber;

    // Демо: заявка никуда не отправляется, корзина очищается
    cart = [];
    saveCart();
    renderCart();
    checkoutForm.reset();
    clearCheckoutErrors();
    showView('success');
    window.setTimeout(function () {
      if (drawerOpen) checkoutDoneBtn.focus({ preventScroll: true });
    }, reduceMotion.matches ? 0 : 60);
  });

  renderCart();

  /* ------------------------------------------------------------------------
     ПОДПИСКА НА ПИСЬМА (демо-валидация)
     ------------------------------------------------------------------------ */
  var subscribeForm = $('#subscribe-form');
  var subscribeEmail = $('#subscribe-email');
  var subscribeStatus = $('#subscribe-status');

  function setSubscribeStatus(message, type) {
    subscribeStatus.textContent = message;
    subscribeStatus.classList.remove('is-error', 'is-success');
    if (type) subscribeStatus.classList.add('is-' + type);
  }

  subscribeEmail.addEventListener('input', function () {
    if (subscribeEmail.getAttribute('aria-invalid') === 'true') {
      subscribeEmail.removeAttribute('aria-invalid');
      if (subscribeStatus.classList.contains('is-error')) setSubscribeStatus('', '');
    }
  });

  subscribeForm.addEventListener('submit', function (event) {
    event.preventDefault();
    var email = subscribeEmail.value.trim();
    var valid = /^[^\s@]+@[^\s@]+\.[A-Za-zА-Яа-яЁё]{2,}$/.test(email) && email.length <= 254;
    if (!valid) {
      subscribeEmail.setAttribute('aria-invalid', 'true');
      setSubscribeStatus('Почта какая-то не та. Проверь адрес и попробуй ещё раз.', 'error');
      subscribeEmail.focus();
      return;
    }
    subscribeEmail.removeAttribute('aria-invalid');
    subscribeForm.reset();
    setSubscribeStatus('Готово. Письма со двора придут на ' + email + '.', 'success');
  });

  /* ------------------------------------------------------------------------
     МОБИЛЬНОЕ МЕНЮ
     ------------------------------------------------------------------------ */
  var mobileMenu = $('#mobile-menu');
  var burger = $('#burger');
  var menuOpen = false;

  function setMenu(open, returnFocus) {
    menuOpen = open;
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    mobileMenu.classList.toggle('is-open', open);
    mobileMenu.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (open) {
      doc.body.classList.add('no-scroll');
    } else if (!drawerOpen) {
      doc.body.classList.remove('no-scroll');
    }
    if (open) {
      var firstLink = $('.mobile-menu__link', mobileMenu);
      if (firstLink) firstLink.focus();
    } else if (returnFocus !== false) {
      burger.focus({ preventScroll: true });
    }
  }

  burger.addEventListener('click', function () { setMenu(!menuOpen); });

  $$('.mobile-menu a').forEach(function (link) {
    link.addEventListener('click', function () {
      if (menuOpen) setMenu(false, false);
    });
  });

  var desktopQuery = window.matchMedia('(min-width: 960px)');
  function onDesktopChange(event) {
    if (event.matches && menuOpen) setMenu(false, false);
  }
  if (typeof desktopQuery.addEventListener === 'function') desktopQuery.addEventListener('change', onDesktopChange);
  else if (typeof desktopQuery.addListener === 'function') desktopQuery.addListener(onDesktopChange);

  /* ------------------------------------------------------------------------
     КЛАВИАТУРА: Escape + ловушка фокуса в шторке
     ------------------------------------------------------------------------ */
  doc.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
      if (drawerOpen) {
        event.preventDefault();
        closeDrawer();
      } else if (menuOpen) {
        event.preventDefault();
        setMenu(false);
      }
      return;
    }

    if (event.key === 'Tab' && drawerOpen) {
      var focusable = focusableInDrawer();
      if (!focusable.length) { event.preventDefault(); return; }
      var first = focusable[0];
      var last = focusable[focusable.length - 1];
      var active = doc.activeElement;
      if (!cartDrawer.contains(active)) {
        event.preventDefault();
        (event.shiftKey ? last : first).focus();
      } else if (event.shiftKey && active === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && active === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });

  /* ------------------------------------------------------------------------
     ПОЯВЛЕНИЕ ПРИ СКРОЛЛЕ
     ------------------------------------------------------------------------ */
  var revealEls = $$('[data-reveal]');

  function revealAll() {
    revealEls.forEach(function (el) { el.classList.add('is-visible'); });
  }

  if (reduceMotion.matches || !('IntersectionObserver' in window)) {
    revealAll();
  } else {
    var revealObserver = new IntersectionObserver(function (entries, observer) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -7% 0px', threshold: 0.06 });
    revealEls.forEach(function (el) { revealObserver.observe(el); });
  }

  /* ------------------------------------------------------------------------
     ХЕДЕР, ПРОГРЕСС, ПАРАЛЛАКС, АКТИВНЫЙ ПУНКТ МЕНЮ
     ------------------------------------------------------------------------ */
  var header = $('#site-header');
  var progressBar = $('#scroll-progress-bar');
  var heroBg = $('.hero__bg');
  var parallaxEls = $$('[data-parallax]');
  var navLinks = $$('.nav__link');
  var spySections = ['manifest', 'catalog', 'garage', 'lookbook']
    .map(function (id) { return doc.getElementById(id); })
    .filter(Boolean);

  var scrollTicking = false;

  function updateScrollUI() {
    scrollTicking = false;
    var y = window.pageYOffset || doc.documentElement.scrollTop || 0;
    var viewportH = window.innerHeight || doc.documentElement.clientHeight;

    header.classList.toggle('is-scrolled', y > 20);

    var scrollable = doc.documentElement.scrollHeight - viewportH;
    var progress = scrollable > 0 ? Math.min(1, Math.max(0, y / scrollable)) : 0;
    progressBar.style.transform = 'scaleX(' + progress.toFixed(4) + ')';

    if (!reduceMotion.matches) {
      parallaxEls.forEach(function (el) {
        var speed = parseFloat(el.dataset.parallax) || 0;
        if (!speed) return;
        var rect = el.getBoundingClientRect();
        if (rect.bottom > -200 && rect.top < viewportH + 200) {
          var offset = (y * speed).toFixed(2);
          el.style.transform = 'translate3d(0, ' + offset + 'px, 0) scale(1.04)';
        }
      });
    }

    var currentId = '';
    spySections.forEach(function (section) {
      var rect = section.getBoundingClientRect();
      var probe = viewportH * 0.36;
      if (rect.top <= probe && rect.bottom > probe) currentId = section.id;
    });
    navLinks.forEach(function (link) {
      var active = link.dataset.nav === currentId;
      link.classList.toggle('is-active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }

  function requestScrollUI() {
    if (scrollTicking) return;
    scrollTicking = true;
    window.requestAnimationFrame(updateScrollUI);
  }

  window.addEventListener('scroll', requestScrollUI, { passive: true });
  window.addEventListener('resize', requestScrollUI);
  window.addEventListener('load', requestScrollUI);

  if (typeof reduceMotion.addEventListener === 'function') {
    reduceMotion.addEventListener('change', function (event) {
      if (event.matches) {
        parallaxEls.forEach(function (el) { el.style.transform = ''; });
        revealAll();
      }
      requestScrollUI();
    });
  }

  updateScrollUI();

  /* ------------------------------------------------------------------------
     ЛУКБУК: горизонтальный слайдер
     ------------------------------------------------------------------------ */
  var track = $('#lookbook-track');
  var slides = $$('.look-slide', track);
  var prevBtn = $('#lookbook-prev');
  var nextBtn = $('#lookbook-next');
  var currentEl = $('#lookbook-current');
  var totalEl = $('#lookbook-total');
  var lookProgress = $('#lookbook-progress');

  function lookStep() {
    if (slides.length < 2) return track.clientWidth || 1;
    var a = slides[0].getBoundingClientRect();
    var b = slides[1].getBoundingClientRect();
    var step = b.left - a.left;
    return step > 0 ? step : a.width;
  }

  function lookMax() {
    return Math.max(0, track.scrollWidth - track.clientWidth);
  }

  function lookIndex() {
    var max = lookMax();
    if (max <= 1 || slides.length < 2) return 0;
    var left = Math.max(0, Math.min(max, track.scrollLeft));
    if (left >= max - 2) return slides.length - 1;
    var index = Math.round(left / lookStep());
    return Math.max(0, Math.min(slides.length - 1, index));
  }

  function updateLookbook() {
    var total = slides.length;
    if (!total) return;
    var max = lookMax();
    var left = Math.max(0, Math.min(max, track.scrollLeft));
    var index = lookIndex();

    currentEl.textContent = pad2(index + 1);
    totalEl.textContent = pad2(total);

    var ratio = max > 1 ? left / max : 0;
    var thumb = track.scrollWidth > 0 ? Math.max(14, Math.min(100, (track.clientWidth / track.scrollWidth) * 100)) : 25;
    lookProgress.style.width = thumb.toFixed(2) + '%';
    lookProgress.style.transform = 'translateX(' + (ratio * (100 - thumb) / thumb * 100).toFixed(2) + '%)';

    prevBtn.disabled = left <= 1;
    nextBtn.disabled = left >= max - 1;
  }

  function goToLook(index) {
    var total = slides.length;
    if (!total) return;
    var clamped = Math.max(0, Math.min(total - 1, index));
    var max = lookMax();
    var target = clamped === total - 1 ? max : Math.min(max, clamped * lookStep());
    if (typeof track.scrollTo === 'function') {
      track.scrollTo({ left: target, behavior: reduceMotion.matches ? 'auto' : 'smooth' });
    } else {
      track.scrollLeft = target;
    }
  }

  prevBtn.addEventListener('click', function () { goToLook(lookIndex() - 1); });
  nextBtn.addEventListener('click', function () { goToLook(lookIndex() + 1); });

  // Клик по подписи «Листай вбок» листает вперёд
  var lookHint = $('.lookbook__hint');
  if (lookHint) {
    lookHint.style.cursor = 'pointer';
    lookHint.addEventListener('click', function () { goToLook(lookIndex() + 1); });
  }

  track.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowRight') { event.preventDefault(); goToLook(lookIndex() + 1); }
    else if (event.key === 'ArrowLeft') { event.preventDefault(); goToLook(lookIndex() - 1); }
    else if (event.key === 'Home') { event.preventDefault(); goToLook(0); }
    else if (event.key === 'End') { event.preventDefault(); goToLook(slides.length - 1); }
  });

  var lookTicking = false;
  track.addEventListener('scroll', function () {
    if (lookTicking) return;
    lookTicking = true;
    window.requestAnimationFrame(function () {
      lookTicking = false;
      updateLookbook();
    });
  }, { passive: true });

  window.addEventListener('resize', updateLookbook);
  updateLookbook();

  /* ------------------------------------------------------------------------
     МЕЛОЧИ: год в подвале не трогаем, но привет в консоли
     ------------------------------------------------------------------------ */
  // Если пользователь открыл страницу с якорем — после загрузки шрифтов
  // пересчитываем раскладку слайдера и прогресса.
  if (doc.fonts && doc.fonts.ready && typeof doc.fonts.ready.then === 'function') {
    doc.fonts.ready.then(function () {
      updateLookbook();
      requestScrollUI();
    }).catch(function () {});
  }
})();
