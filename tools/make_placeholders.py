"""Генерирует векторные заглушки для товаров, лукбука и фавикон.

Все SVG — самостоятельные файлы с ч/б палитрой (#0A0A0A / #1A1A1A / #3A3A3A / #B0B0B0 / #F2F2F2).
Их легко заменить своими фото: имена файлов и переменные CSS описаны в README.md.

Запуск: python tools/make_placeholders.py
"""
from __future__ import annotations

import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

INK = "#0A0A0A"
GRAPHITE = "#1A1A1A"
STEEL = "#3A3A3A"
MID = "#7D7D7D"
LIGHT = "#B0B0B0"
WHITE = "#F2F2F2"


# --------------------------------------------------------------------------- #
#  Общие строительные блоки
# --------------------------------------------------------------------------- #
def defs(seed: int = 1, bg1: str = "#2b2b2b", bg2: str = "#101010", extra: str = "") -> str:
    return f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg1}"/>
      <stop offset=".55" stop-color="#181818"/>
      <stop offset="1" stop-color="{bg2}"/>
    </linearGradient>
    <radialGradient id="spot" cx="50%" cy="44%" r="58%">
      <stop offset="0" stop-color="#9a9a9a" stop-opacity=".38"/>
      <stop offset=".55" stop-color="#4a4a4a" stop-opacity=".14"/>
      <stop offset="1" stop-color="#000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="vignette" cx="50%" cy="46%" r="72%">
      <stop offset=".52" stop-color="#000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000" stop-opacity=".72"/>
    </radialGradient>
    <linearGradient id="cloth" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#626262"/>
      <stop offset=".42" stop-color="#3b3b3b"/>
      <stop offset="1" stop-color="#222"/>
    </linearGradient>
    <linearGradient id="cloth2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#4c4c4c"/>
      <stop offset=".5" stop-color="#2c2c2c"/>
      <stop offset="1" stop-color="#191919"/>
    </linearGradient>
    <linearGradient id="clothLight" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7a7a7a"/>
      <stop offset=".45" stop-color="#484848"/>
      <stop offset="1" stop-color="#282828"/>
    </linearGradient>
    <linearGradient id="metal" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f2f2f2"/>
      <stop offset=".28" stop-color="#9c9c9c"/>
      <stop offset=".52" stop-color="#4d4d4d"/>
      <stop offset=".76" stop-color="#bdbdbd"/>
      <stop offset="1" stop-color="#e4e4e4"/>
    </linearGradient>
    <pattern id="checker" width="40" height="40" patternUnits="userSpaceOnUse">
      <rect width="40" height="40" fill="#161616"/>
      <rect width="20" height="20" fill="#e4e4e4"/>
      <rect x="20" y="20" width="20" height="20" fill="#e4e4e4"/>
    </pattern>
    <pattern id="rib" width="12" height="12" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" fill="#2e2e2e"/>
      <rect width="3" height="12" fill="#555"/>
    </pattern>
    <filter id="noise" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency=".82" numOctaves="3" seed="{seed}" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="18"/>
    </filter>
    {extra}
  </defs>"""


def bg_layer(ghost: str = "12", seed: int = 1, ghost_size: int = 560, ghost_y: int = 690,
             bg1: str = "#2b2b2b", bg2: str = "#101010", extra_defs: str = "", ghost_x: int = 400) -> str:
    rnd = random.Random(seed)
    stripes = []
    for i in range(5):
        x = 590 + i * 28
        stripes.append(f'<path d="M{x} 0 L{x + 150} 0 L{x - 40} 250 L{x - 190} 250 Z" fill="#F2F2F2" opacity="{0.035 + i * 0.008:.3f}"/>')
    return f"""
  {defs(seed=seed, bg1=bg1, bg2=bg2, extra=extra_defs)}
  <rect width="800" height="1000" fill="url(#bg)"/>
  <g aria-hidden="true">{''.join(stripes)}</g>
  <text x="{ghost_x}" y="{ghost_y}" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="{ghost_size}"
        fill="#F2F2F2" fill-opacity=".028" stroke="#F2F2F2" stroke-opacity=".10" stroke-width="2" letter-spacing="4">{ghost}</text>
  <ellipse cx="400" cy="470" rx="400" ry="470" fill="url(#spot)"/>
  <g opacity=".12" stroke="#B0B0B0" stroke-width="1">
    <path d="M56 0V1000M744 0V1000"/>
    <path d="M0 86H800M0 920H800"/>
  </g>
  <g fill="#B0B0B0" opacity=".35">
    <path d="M34 34h22v2H36v20h-2zM766 34h-22v2h20v20h2zM34 966h22v-2H36v-20h-2zM766 966h-22v-2h20v-20h2z"/>
  </g>"""


def overlay(index: int, total: int = 12, caption: str = "12R / WINTER SERIES", seed: int = 1) -> str:
    return f"""
  <rect width="800" height="1000" fill="url(#vignette)"/>
  <g font-family="Arial, Helvetica, sans-serif" font-weight="700" fill="#B0B0B0">
    <text x="52" y="948" font-size="13" letter-spacing="3" opacity=".72">12-ЫЙ РЭЙСИНГ / ЗИМА 26</text>
    <text x="52" y="970" font-size="11" letter-spacing="2.2" opacity=".38">{caption}</text>
    <text x="748" y="948" text-anchor="end" font-size="13" letter-spacing="2.5" opacity=".72">{index:02d} / {total:02d}</text>
    <text x="748" y="970" text-anchor="end" font-size="11" letter-spacing="2.2" opacity=".38">ГАРАЖ 2112</text>
  </g>
  <rect width="800" height="1000" fill="#808080" filter="url(#noise)" opacity=".16" style="mix-blend-mode:overlay"/>"""


def ground(cx: float = 400, cy: float = 860, rx: float = 250, ry: float = 30, op: float = 0.55) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}" filter="url(#soft)"/>'


def reflective_band(x: float, y: float, w: float, h: float = 10, rot: float = 0) -> str:
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E4E4E4" opacity=".92"/>'
            f'<rect x="{x}" y="{y + h}" width="{w}" height="3" fill="#8C8C8C" opacity=".55"/></g>')


def rib_lines(x1: float, x2: float, y1: float, y2: float, step: float = 12, color: str = "#777", op: float = 0.5, width: float = 1.5) -> str:
    parts = []
    x = x1
    while x <= x2:
        parts.append(f'<path d="M{x:.1f} {y1} L{x:.1f} {y2}" stroke="{color}" stroke-width="{width}" opacity="{op}"/>')
        x += step
    return "".join(parts)


# --------------------------------------------------------------------------- #
#  HOODIE / ZIP JACKET / PANTS
# --------------------------------------------------------------------------- #
SLEEVE_L = "M252 322 C226 318 204 332 192 356 L94 584 C84 604 90 626 108 638 L150 660 C168 670 188 662 198 644 L262 512 L272 454 Z"


def pants_group(style: str = "dvor", uid: str = "p") -> str:
    stripe = {"dvor": "#DADADA", "2112": "#DADADA", "garage": "#8F8F8F"}[style]
    check = ""
    if style == "2112":
        check = f'<rect x="262" y="520" width="52" height="120" fill="url(#checker)" clip-path="url(#{uid}-leg-l)" opacity=".9"/>'
    return f"""
  <g id="{uid}-pants">
    <clipPath id="{uid}-leg-l"><path d="M290 294 L398 294 L402 460 L374 832 C350 846 316 846 292 832 L262 470 Z"/></clipPath>
    <clipPath id="{uid}-leg-r"><path d="M510 294 L402 294 L398 460 L426 832 C450 846 484 846 508 832 L538 470 Z"/></clipPath>
    <path d="M290 294 L398 294 L402 460 L374 832 C350 846 316 846 292 832 L262 470 Z" fill="url(#cloth2)" stroke="#707070" stroke-width="3" stroke-linejoin="round"/>
    <path d="M510 294 L402 294 L398 460 L426 832 C450 846 484 846 508 832 L538 470 Z" fill="url(#cloth)" stroke="#707070" stroke-width="3" stroke-linejoin="round"/>
    <!-- боковые полосы -->
    <path d="M286 302 L263 470 L297 820" fill="none" stroke="{stripe}" stroke-width="9" stroke-linecap="square"/>
    <path d="M514 302 L537 470 L503 820" fill="none" stroke="{stripe}" stroke-width="9" stroke-linecap="square"/>
    <path d="M286 302 L263 470 L297 820" fill="none" stroke="#6c6c6c" stroke-width="2" stroke-dasharray="6 6"/>
    <path d="M514 302 L537 470 L503 820" fill="none" stroke="#6c6c6c" stroke-width="2" stroke-dasharray="6 6"/>
    {check}
    <!-- манжеты -->
    <path d="M292 832 C316 846 350 846 374 832 L376 870 C350 885 314 885 290 870 Z" fill="#2b2b2b" stroke="#777" stroke-width="2.5"/>
    <path d="M508 832 C484 846 450 846 426 832 L424 870 C450 885 486 885 510 870 Z" fill="#2b2b2b" stroke="#777" stroke-width="2.5"/>
    {rib_lines(302, 366, 842, 872, 9, "#888", .45)}
    {rib_lines(434, 498, 842, 872, 9, "#888", .45)}
    <!-- пояс -->
    <rect x="286" y="240" width="228" height="58" rx="4" fill="#303030" stroke="#7a7a7a" stroke-width="3"/>
    {rib_lines(294, 506, 246, 292, 10, "#8b8b8b", .35)}
    <path d="M392 292 C386 330 366 360 350 372" fill="none" stroke="#c9c9c9" stroke-width="5" stroke-linecap="round"/>
    <path d="M408 292 C414 330 434 360 450 372" fill="none" stroke="#c9c9c9" stroke-width="5" stroke-linecap="round"/>
    <rect x="346" y="370" width="10" height="22" rx="3" fill="#e0e0e0"/>
    <rect x="444" y="370" width="10" height="22" rx="3" fill="#e0e0e0"/>
    <!-- складки -->
    <path d="M330 500 C324 580 322 660 332 760 M470 500 C476 580 478 660 468 760" fill="none" stroke="#9a9a9a" stroke-width="2" opacity=".28"/>
    <path d="M300 620 C330 630 358 630 384 622 M500 620 C470 630 442 630 416 622" fill="none" stroke="#0c0c0c" stroke-width="3" opacity=".5"/>
  </g>"""


def hoodie_front(style: str = "dvor", uid: str = "h") -> str:
    """Худи-зипка, вид спереди. style: dvor | garage"""
    is_zip = style == "garage"
    chest_text = "РЭЙСИНГ" if style == "garage" else "12"
    chest_size = 46 if style == "garage" else 96
    chest_font = "'Arial Narrow', Arial, sans-serif" if style == "garage" else "Impact, 'Arial Narrow', Arial, sans-serif"
    chest_y = 478 if style == "garage" else 494
    chest_ls = 2 if style == "garage" else 0
    collar = ""
    if is_zip:
        collar = f"""
      <path d="M322 300 L330 268 C360 258 440 258 470 268 L478 300 C440 318 360 318 322 300 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3"/>
      <path d="M400 286 V742" stroke="#0d0d0d" stroke-width="7"/>
      <path d="M400 286 V742" stroke="#9a9a9a" stroke-width="2" stroke-dasharray="3 5"/>
      <rect x="391" y="292" width="18" height="34" rx="3" fill="url(#metal)" stroke="#4a4a4a" stroke-width="2"/>
      <path d="M400 326 V352" stroke="#d0d0d0" stroke-width="3"/>"""
    else:
        collar = f"""
      <path d="M314 306 C314 242 354 204 400 204 C446 204 486 242 486 306 C460 330 430 338 400 338 C370 338 340 330 314 306 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3"/>
      <path d="M342 290 C356 322 444 322 458 290 C442 304 358 304 342 290 Z" fill="#0e0e0e"/>
      <path d="M334 272 C360 244 440 244 466 272" fill="none" stroke="#9c9c9c" stroke-width="2" opacity=".45"/>
      <path d="M372 322 C368 350 366 380 368 410 M428 322 C432 350 434 380 432 410" fill="none" stroke="#d0d0d0" stroke-width="4.5" stroke-linecap="round"/>
      <rect x="364" y="408" width="8" height="20" rx="3" fill="#e4e4e4"/>
      <rect x="428" y="408" width="8" height="20" rx="3" fill="#e4e4e4"/>"""

    check_band = ""
    if style == "dvor":
        check_band = f'<rect x="64" y="560" width="190" height="46" fill="url(#checker)" clip-path="url(#{uid}-sleeve-l)" opacity=".92" transform="rotate(-24 110 590)"/>'
    elif style == "garage":
        check_band = f'<rect x="472" y="566" width="220" height="44" fill="url(#checker)" clip-path="url(#{uid}-sleeve-r)" opacity=".92" transform="rotate(24 690 590)"/>'

    return f"""
  <g id="{uid}-hoodie">
    <clipPath id="{uid}-sleeve-l"><path d="{SLEEVE_L}"/></clipPath>
    <clipPath id="{uid}-sleeve-r"><path d="{SLEEVE_L}" transform="translate(800 0) scale(-1 1)"/></clipPath>
    <!-- рукава -->
    <path d="{SLEEVE_L}" fill="url(#cloth2)" stroke="#777" stroke-width="3" stroke-linejoin="round"/>
    <path d="{SLEEVE_L}" fill="url(#cloth)" stroke="#777" stroke-width="3" stroke-linejoin="round" transform="translate(800 0) scale(-1 1)"/>
    <!-- манжеты рукавов -->
    <path d="M106 612 L206 624 L198 660 C184 676 160 670 148 660 L92 634 Z" fill="#2c2c2c" stroke="#7a7a7a" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M694 612 L594 624 L602 660 C616 676 640 670 652 660 L708 634 Z" fill="#2c2c2c" stroke="#7a7a7a" stroke-width="2.5" stroke-linejoin="round"/>
    {reflective_band(108, 606, 92, 10, 7)}
    {reflective_band(600, 616, 92, 10, -7)}
    {check_band}
    <!-- задняя часть капюшона -->
    <path d="M312 300 C310 224 352 188 400 188 C448 188 490 224 488 300 Z" fill="#282828" stroke="#777" stroke-width="3"/>
    <!-- корпус -->
    <path d="M316 296 C350 284 450 284 484 296 L552 322 L530 456 L552 716 C470 742 330 742 248 716 L270 456 L248 322 Z" fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>
    <!-- блик по ткани -->
    <path d="M300 310 C282 420 282 560 272 690" fill="none" stroke="#a0a0a0" stroke-width="3" opacity=".22"/>
    <path d="M334 300 C332 360 328 420 322 470" fill="none" stroke="#bdbdbd" stroke-width="2" opacity=".18"/>
    <!-- шов плеча -->
    <path d="M272 454 C300 438 326 430 340 430 M528 454 C500 438 474 430 460 430" fill="none" stroke="#8a8a8a" stroke-width="2" opacity=".45"/>
    <!-- карман-кенгуру -->
    <path d="M322 604 C360 588 440 588 478 604 L500 700 C440 716 360 716 300 700 Z" fill="#262626" fill-opacity=".72" stroke="#8d8d8d" stroke-width="2.5"/>
    <path d="M322 604 C310 636 306 668 300 700 M478 604 C490 636 494 668 500 700" fill="none" stroke="#b0b0b0" stroke-width="2.5" opacity=".55"/>
    <!-- нижняя резинка -->
    <path d="M248 700 C330 724 470 724 552 700 L554 742 C470 768 330 768 246 742 Z" fill="#2c2c2c" stroke="#777" stroke-width="2.5"/>
    <g clip-path="url(#h-hem-{uid})">{rib_lines(256, 548, 706, 760, 10, "#8a8a8a", .38)}</g>
    <clipPath id="h-hem-{uid}"><path d="M248 700 C330 724 470 724 552 700 L554 742 C470 768 330 768 246 742 Z"/></clipPath>
    {collar}
    <!-- принт -->
    <text x="400" y="{chest_y}" text-anchor="middle" font-family="{chest_font}" font-weight="700" font-size="{chest_size}" letter-spacing="{chest_ls}" fill="#EDEDED">{chest_text}</text>
    <rect x="360" y="{chest_y + 14}" width="80" height="4" fill="#DADADA" opacity=".8"/>
    {reflective_band(286, 548, 104, 11, 0)}
    {reflective_band(410, 548, 104, 11, 0)}
    <!-- трафаретные штрихи -->
    <path d="M286 560 H330 M470 560 H514" stroke="#0d0d0d" stroke-width="5" opacity=".55"/>
  </g>"""


def hoodie_back(uid: str = "hb") -> str:
    return f"""
  <g id="{uid}-hoodie-back">
    <clipPath id="{uid}-sl"><path d="{SLEEVE_L}"/></clipPath>
    <clipPath id="{uid}-sr"><path d="{SLEEVE_L}" transform="translate(800 0) scale(-1 1)"/></clipPath>
    <path d="{SLEEVE_L}" fill="url(#cloth)" stroke="#777" stroke-width="3" stroke-linejoin="round"/>
    <path d="{SLEEVE_L}" fill="url(#cloth2)" stroke="#777" stroke-width="3" stroke-linejoin="round" transform="translate(800 0) scale(-1 1)"/>
    <path d="M106 612 L206 624 L198 660 C184 676 160 670 148 660 L92 634 Z" fill="#2c2c2c" stroke="#7a7a7a" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M694 612 L594 624 L602 660 C616 676 640 670 652 660 L708 634 Z" fill="#2c2c2c" stroke="#7a7a7a" stroke-width="2.5" stroke-linejoin="round"/>
    <!-- чек-флаг на рукаве -->
    <rect x="472" y="560" width="220" height="50" fill="url(#checker)" clip-path="url(#{uid}-sr)" opacity=".94" transform="rotate(24 690 590)"/>
    {reflective_band(108, 606, 92, 10, 7)}
    {reflective_band(600, 616, 92, 10, -7)}
    <!-- капюшон сзади -->
    <path d="M314 306 C312 236 352 200 400 200 C448 200 488 236 486 306 C458 334 430 342 400 342 C370 342 342 334 314 306 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3"/>
    <path d="M400 218 V330" stroke="#8c8c8c" stroke-width="2" opacity=".5"/>
    <path d="M346 318 C366 336 434 336 454 318" fill="none" stroke="#9a9a9a" stroke-width="2" opacity=".5"/>
    <!-- корпус -->
    <path d="M316 296 C350 284 450 284 484 296 L552 322 L530 456 L552 716 C470 742 330 742 248 716 L270 456 L248 322 Z" fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>
    <path d="M300 320 C286 430 284 560 274 696" fill="none" stroke="#a6a6a6" stroke-width="3" opacity=".2"/>
    <path d="M248 698 C330 722 470 722 552 698 L554 742 C470 768 330 768 246 742 Z" fill="#2c2c2c" stroke="#777" stroke-width="2.5"/>
    <clipPath id="{uid}-hem"><path d="M248 698 C330 722 470 722 552 698 L554 742 C470 768 330 768 246 742 Z"/></clipPath>
    <g clip-path="url(#{uid}-hem)">{rib_lines(256, 548, 704, 760, 10, "#8a8a8a", .38)}</g>
    <!-- большой принт 12 -->
    <g transform="rotate(-3 400 500)">
      <path d="M276 404 L322 404 M282 426 L328 426 M288 448 L334 448" stroke="#E4E4E4" stroke-width="7" opacity=".7"/>
      <text x="408" y="592" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="224" fill="#EDEDED" letter-spacing="2">12</text>
      <text x="410" y="638" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="31" letter-spacing="7" fill="#DADADA">РЭЙСИНГ</text>
      <rect x="336" y="654" width="148" height="6" fill="#E4E4E4" opacity=".85"/>
    </g>
  </g>"""


def suit_svg(kind: str) -> str:
    """kind: dvor (худи спереди + штаны), 2112 (худи со спины + штаны), garage (зипка + штаны)."""
    specs = {
        "dvor": dict(seed=11, ghost="12", bg1="#303030", bg2="#0e0e0e", index=1),
        "2112": dict(seed=22, ghost="2112", bg1="#272727", bg2="#0c0c0c", index=2),
        "garage": dict(seed=33, ghost="12", bg1="#343434", bg2="#111", index=3),
    }[kind]
    if kind == "2112":
        main = f"""
    <g transform="translate(88 44) scale(0.86)">{hoodie_back(uid='mb')}</g>
    <g transform="translate(28 128) scale(0.46)">{pants_group('2112', uid='mp')}</g>
    {ground(470, 884, 300, 26, .6)}"""
    else:
        draw = hoodie_front(style=kind, uid=f"m{kind}")
        main = f"""
    <g transform="translate(-32 26) scale(0.93)">{draw}</g>
    <g transform="translate(430 140) scale(0.44)">{pants_group(kind, uid=f'mp{kind}')}</g>
    {ground(410, 884, 310, 28, .62)}"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="Заглушка: спортивный костюм">
  {bg_layer(ghost=specs['ghost'], seed=specs['seed'], ghost_size=540 if kind != '2112' else 300, ghost_y=760 if kind != '2112' else 700, bg1=specs['bg1'], bg2=specs['bg2'])}
  {main}
  {overlay(specs['index'], seed=specs['seed'])}
</svg>
"""


# --------------------------------------------------------------------------- #
#  PUFFERS
# --------------------------------------------------------------------------- #
PUFFER_BODY = "M300 282 C345 258 455 258 500 282 L556 360 L566 500 L570 716 C480 746 320 746 230 716 L234 500 L244 360 Z"
PUFFER_SLEEVE = "M292 288 C254 280 220 300 206 338 L116 590 C106 626 126 662 162 676 L198 684 C230 690 252 670 258 638 L284 520 L302 420 Z"
PUFFER_SLEEVE_R = f'<path d="{PUFFER_SLEEVE}" transform="translate(800 0) scale(-1 1)"/>'


def puffer_body_quilt(uid: str, ys: list[int], x0: int = 232, x1: int = 568) -> str:
    parts = []
    for y in ys:
        parts.append(f'<path d="M{x0} {y} C330 {y + 22} 470 {y + 22} {x1} {y}" fill="none" stroke="#8a8a8a" stroke-width="2.4" opacity=".72"/>')
        parts.append(f'<path d="M{x0} {y + 8} C330 {y + 30} 470 {y + 30} {x1} {y + 8}" fill="none" stroke="#0c0c0c" stroke-width="4" opacity=".42"/>')
    return "".join(parts)


def puffer_sleeve_quilt(uid: str, ys: list[int]) -> str:
    parts = []
    for y in ys:
        parts.append(f'<path d="M90 {y} C150 {y - 26} 230 {y - 22} 300 {y + 10}" fill="none" stroke="#8a8a8a" stroke-width="2.2" opacity=".7"/>')
        parts.append(f'<path d="M90 {y + 8} C150 {y - 18} 230 {y - 14} 300 {y + 18}" fill="none" stroke="#0c0c0c" stroke-width="3.6" opacity=".38"/>')
    return "".join(parts)


def puffer_front(kind: str = "noch") -> str:
    uid = f"pf{kind}"
    longer = kind == "dym"
    shift = 14 if longer else 0
    defs_extra = f"""
    <clipPath id="{uid}-body"><path d="{PUFFER_BODY}"/></clipPath>
    <clipPath id="{uid}-sl"><path d="{PUFFER_SLEEVE}"/></clipPath>
    <clipPath id="{uid}-sr"><path d="{PUFFER_SLEEVE}" transform="translate(800 0) scale(-1 1)"/></clipPath>"""
    sleeve_quilt = puffer_sleeve_quilt(uid, [384, 442, 500, 558, 616])
    body_y = [352, 416, 480, 544, 608, 672]
    hood_or_collar = ""
    if kind == "noch":
        hood_or_collar = f"""
      <path d="M304 292 C298 218 344 176 400 176 C456 176 502 218 496 292 C470 334 440 350 400 350 C360 350 330 334 304 292 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3.5"/>
      <path d="M336 286 C348 330 452 330 464 286 C444 308 356 308 336 286 Z" fill="#0c0c0c"/>
      <path d="M326 262 C346 218 454 218 474 262" fill="none" stroke="#a6a6a6" stroke-width="2.4" opacity=".4"/>
      <path d="M370 328 C364 362 360 392 362 424 M430 328 C436 362 440 392 438 424" fill="none" stroke="#DADADA" stroke-width="5" stroke-linecap="round"/>
      <rect x="357" y="422" width="9" height="24" rx="3" fill="#E8E8E8"/>
      <rect x="434" y="422" width="9" height="24" rx="3" fill="#E8E8E8"/>"""
    else:
        hood_or_collar = f"""
      <path d="M326 300 C320 268 338 244 368 240 C384 252 416 252 432 240 C462 244 480 268 474 300 C456 334 426 348 400 348 C374 348 344 334 326 300 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3.5"/>
      <path d="M350 286 C370 304 430 304 450 286" fill="none" stroke="#9e9e9e" stroke-width="2.2" opacity=".55"/>
      <path d="M334 366 H466" stroke="#0c0c0c" stroke-width="6" opacity=".5"/>"""

    check = ""
    if kind == "noch":
        check = f'<rect x="64" y="502" width="210" height="50" fill="url(#checker)" clip-path="url(#{uid}-sl)" opacity=".94" transform="rotate(-24 120 540)"/>'
    elif kind == "beton":
        check = f'<rect x="472" y="510" width="230" height="52" fill="url(#checker)" clip-path="url(#{uid}-sr)" opacity=".94" transform="rotate(24 690 540)"/>'

    chest = ""
    if kind == "noch":
        chest = f"""
      <text x="400" y="486" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="86" fill="#EDEDED">12</text>
      <rect x="354" y="500" width="92" height="4" fill="#DADADA" opacity=".8"/>
      {reflective_band(292, 570, 94, 10)}
      {reflective_band(414, 570, 94, 10)}"""
    else:
        chest = f"""
      <text x="400" y="464" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="66" fill="#EDEDED" letter-spacing="2">2112</text>
      <text x="400" y="492" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="21" letter-spacing="5" fill="#CFCFCF">РЭЙСИНГ</text>
      {reflective_band(252, 588, 296, 12)}
      <path d="M292 520 C320 512 352 514 378 524 M508 520 C480 512 448 514 422 524" fill="none" stroke="#8c8c8c" stroke-width="2.4" opacity=".6"/>"""

    return f"""
  <g id="{uid}">
    {defs_extra}
    <g class="puffer-sleeves">
      <path d="{PUFFER_SLEEVE}" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>
      {PUFFER_SLEEVE_R.replace('/>', ' fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>')}
      <g clip-path="url(#{uid}-sl)">{sleeve_quilt}</g>
      <g clip-path="url(#{uid}-sr)"><g transform="translate(800 0) scale(-1 1)">{sleeve_quilt}</g></g>
      <!-- манжеты -->
      <path d="M138 652 C152 676 182 682 204 672 L238 688 C224 712 184 712 158 698 L122 676 Z" fill="#2a2a2a" stroke="#777" stroke-width="2.5"/>
      <path d="M662 652 C648 676 618 682 596 672 L562 688 C576 712 616 712 642 698 L678 676 Z" fill="#2a2a2a" stroke="#777" stroke-width="2.5"/>
      {reflective_band(140, 668, 80, 9, 26)}
      {reflective_band(580, 668, 80, 9, -26)}
      {check}
    </g>
    <!-- корпус -->
    <path d="{PUFFER_BODY}" fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.8" stroke-linejoin="round" transform="translate(0 {shift})"/>
    <g transform="translate(0 {shift})" clip-path="url(#{uid}-body)">
      {puffer_body_quilt(uid, body_y)}
      <path d="M292 300 C274 420 268 560 262 704" fill="none" stroke="#b4b4b4" stroke-width="4" opacity=".18"/>
      <path d="M506 312 C516 440 520 560 522 700" fill="none" stroke="#050505" stroke-width="7" opacity=".35"/>
    </g>
    <!-- молния и карманы -->
    <g transform="translate(0 {shift})">
      <path d="M400 348 V724" stroke="#0b0b0b" stroke-width="8"/>
      <path d="M400 348 V724" stroke="#A0A0A0" stroke-width="2.2" stroke-dasharray="4 5"/>
      <rect x="390" y="350" width="20" height="36" rx="3" fill="url(#metal)" stroke="#3d3d3d" stroke-width="2"/>
      <path d="M400 386 V414" stroke="#DADADA" stroke-width="3"/>
      <path d="M270 610 L308 692 M530 610 L492 692" fill="none" stroke="#0c0c0c" stroke-width="8" opacity=".6"/>
      <path d="M274 606 L312 688 M526 606 L488 688" fill="none" stroke="#C4C4C4" stroke-width="2.6"/>
      <path d="M244 724 C330 742 470 742 556 724" fill="none" stroke="#CFCFCF" stroke-width="2" stroke-dasharray="7 5" opacity=".5"/>
      <path d="M236 730 C244 752 254 760 268 764 M564 730 C556 752 546 760 532 764" fill="none" stroke="#DADADA" stroke-width="3.5"/>
      <circle cx="268" cy="768" r="6" fill="#E4E4E4"/><circle cx="532" cy="768" r="6" fill="#E4E4E4"/>
    </g>
    <g transform="translate(0 {shift})">{hood_or_collar}</g>
    <g transform="translate(0 {shift})">{chest}</g>
  </g>"""


def puffer_back() -> str:
    uid = "pfb"
    body = "M292 286 C340 254 460 254 508 286 L574 366 L582 510 L584 724 C490 754 310 754 216 724 L218 510 L226 366 Z"
    extra = f"""
    <clipPath id="{uid}-body"><path d="{body}"/></clipPath>
    <clipPath id="{uid}-sl"><path d="{PUFFER_SLEEVE}"/></clipPath>
    <clipPath id="{uid}-sr"><path d="{PUFFER_SLEEVE}" transform="translate(800 0) scale(-1 1)"/></clipPath>"""
    ys = [360, 424, 488, 552, 616, 680]
    quilt = "".join(
        f'<path d="M214 {y} C330 {y + 22} 470 {y + 22} 586 {y}" fill="none" stroke="#8a8a8a" stroke-width="2.4" opacity=".72"/>'
        f'<path d="M214 {y + 8} C330 {y + 30} 470 {y + 30} 586 {y + 8}" fill="none" stroke="#0c0c0c" stroke-width="4" opacity=".42"/>'
        for y in ys)
    sleeve_quilt = puffer_sleeve_quilt(uid, [384, 442, 500, 558, 616])
    return f"""
  <g id="{uid}">
    <path d="{PUFFER_SLEEVE}" fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>
    {PUFFER_SLEEVE_R.replace('/>', ' fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3.5" stroke-linejoin="round"/>')}
    <g clip-path="url(#{uid}-sl)">{sleeve_quilt}</g>
    <g transform="translate(800 0) scale(-1 1)" clip-path="url(#{uid}-sl)">{sleeve_quilt}</g>
    <path d="M138 652 C152 676 182 682 204 672 L238 688 C224 712 184 712 158 698 L122 676 Z" fill="#2a2a2a" stroke="#777" stroke-width="2.5"/>
    <path d="M662 652 C648 676 618 682 596 672 L562 688 C576 712 616 712 642 698 L678 676 Z" fill="#2a2a2a" stroke="#777" stroke-width="2.5"/>
    <rect x="472" y="512" width="240" height="54" fill="url(#checker)" clip-path="url(#{uid}-sr)" opacity=".94" transform="rotate(24 700 545)"/>
    {reflective_band(140, 668, 80, 9, 26)}
    {reflective_band(580, 668, 80, 9, -26)}
    <!-- капюшон сзади -->
    <path d="M308 300 C300 220 348 176 400 176 C452 176 500 220 492 300 C462 336 432 350 400 350 C368 350 338 336 308 300 Z" fill="url(#cloth2)" stroke="#7a7a7a" stroke-width="3.5"/>
    <path d="M400 190 V338" stroke="#8a8a8a" stroke-width="2.2" opacity=".55"/>
    <path d="M336 300 C356 322 444 322 464 300" fill="none" stroke="#9a9a9a" stroke-width="2" opacity=".5"/>
    <!-- корпус -->
    <path d="{body}" fill="url(#cloth)" stroke="#7a7a7a" stroke-width="3.8" stroke-linejoin="round"/>
    <g clip-path="url(#{uid}-body)">
      {quilt}
      <path d="M280 300 C254 430 250 570 250 716" fill="none" stroke="#bdbdbd" stroke-width="4" opacity=".2"/>
    </g>
    <path d="M284 330 C330 346 470 346 516 330" fill="none" stroke="#0c0c0c" stroke-width="5" opacity=".4"/>
    <!-- большой принт -->
    <g transform="rotate(-2 400 500)">
      <path d="M250 388 C320 400 480 400 550 388 M260 408 C330 420 470 420 540 408" fill="none" stroke="#EDEDED" stroke-width="6" opacity=".55"/>
      <text x="400" y="620" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="220" fill="#F0F0F0" letter-spacing="2">12</text>
      <text x="402" y="664" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="30" letter-spacing="7" fill="#E0E0E0">РЭЙСИНГ</text>
      <rect x="300" y="678" width="204" height="7" fill="#EDEDED" opacity=".9"/>
      <text x="402" y="716" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="17" letter-spacing="5" fill="#BDBDBD">№ 2112</text>
    </g>
  </g>"""


def puffer_svg(kind: str) -> str:
    specs = {
        "noch": dict(seed=41, ghost="12", bg1="#2e2e2e", bg2="#0c0c0c", index=4, ghost_size=560),
        "dym": dict(seed=52, ghost="2112", bg1="#363636", bg2="#101010", index=5, ghost_size=300),
        "beton": dict(seed=63, ghost="12", bg1="#282828", bg2="#0a0a0a", index=6, ghost_size=560),
    }[kind]
    if kind == "beton":
        art = f'<g transform="translate(0 24) scale(0.98)">{puffer_back()}</g>'
    else:
        art = f'<g transform="translate(0 24) scale(0.98)">{puffer_front(kind)}</g>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="Заглушка: пуховик">
  {bg_layer(ghost=specs['ghost'], seed=specs['seed'], ghost_size=specs['ghost_size'], ghost_y=740, bg1=specs['bg1'], bg2=specs['bg2'])}
  {ground(400, 892, 300, 28, .62)}
  {art}
  {overlay(specs['index'], seed=specs['seed'])}
</svg>
"""


# --------------------------------------------------------------------------- #
#  BANDANAS / BEANIE
# --------------------------------------------------------------------------- #
def bandana_triangle() -> str:
    uid = "bt"
    tri = "M400 236 C410 236 420 246 424 258 L662 632 C676 656 658 678 632 674 C548 660 470 654 400 654 C330 654 252 660 168 674 C142 678 124 656 138 632 L376 258 C380 246 390 236 400 236 Z"
    pattern = []
    # мелкий трафаретный узор
    for row, y in enumerate([368, 414, 460, 506]):
        half = (y - 236) * 0.95
        for i in range(-4, 5):
            x = 400 + i * 58 + (29 if row % 2 else 0)
            if abs(x - 400) < half - 28:
                pattern.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Impact, Arial, sans-serif" font-size="25" fill="#DADADA" opacity=".44">12</text>'
                               f'<circle cx="{x + 20}" cy="{y - 14}" r="2.4" fill="#DADADA" opacity=".42"/>')
    return f"""
  <g id="{uid}">
    <clipPath id="{uid}-clip"><path d="{tri}"/></clipPath>
    <path d="{tri}" fill="url(#cloth)" stroke="#808080" stroke-width="3.5" stroke-linejoin="round"/>
    <g clip-path="url(#{uid}-clip)">
      {''.join(pattern)}
      <path d="M400 300 L618 622 C540 636 460 640 400 640 C340 640 260 636 182 622 Z" fill="none" stroke="#E0E0E0" stroke-width="2.5" stroke-dasharray="10 8" opacity=".5"/>
      <path d="M208 646 C280 654 350 658 400 658 M592 646 C520 654 450 658 400 658" fill="none" stroke="#0c0c0c" stroke-width="5" opacity=".35"/>
      <path d="M400 250 L186 622" fill="none" stroke="#fff" stroke-width="3" opacity=".08"/>
    </g>
    <path d="M368 242 C384 232 416 232 432 242 L458 306 C424 324 376 324 342 306 Z" fill="#2e2e2e" stroke="#858585" stroke-width="3"/>
    <path d="M356 276 C390 288 424 288 446 278 M348 292 C386 306 420 306 452 294" fill="none" stroke="#D8D8D8" stroke-width="6" opacity=".8"/>
    <!-- центральный принт -->
    <text x="400" y="588" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="96" fill="#F0F0F0" letter-spacing="2">12</text>
    <rect x="334" y="604" width="132" height="5" fill="#E4E4E4" opacity=".8"/>
    <!-- узел и хвосты -->
    <path d="M640 640 C684 616 714 630 726 676 C700 704 668 706 640 686 Z" fill="url(#cloth2)" stroke="#808080" stroke-width="3"/>
    <path d="M652 672 C672 712 668 752 646 788 C632 762 628 720 636 684 Z" fill="url(#cloth2)" stroke="#808080" stroke-width="3"/>
  </g>"""


def bandana_square() -> str:
    uid = "bs"
    dia = "M400 200 L688 496 L400 800 L112 496 Z"
    dots = []
    for row in range(9):
        for col in range(9):
            if (row + col) % 2 == 0:
                x = 220 + col * 45
                y = 300 + row * 45
                dots.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#DADADA" opacity=".38"/>')
    corners = [
        (400, 240), (640, 496), (400, 748), (160, 496),
    ]
    corner_bits = "".join(
        f'<g transform="translate({x} {y})"><path d="M0 -26 L24 0 L0 26 L-24 0 Z" fill="none" stroke="#E0E0E0" stroke-width="2.5" opacity=".6"/><text x="0" y="8" text-anchor="middle" font-family="Impact, Arial, sans-serif" font-size="24" fill="#E4E4E4" opacity=".75">12</text></g>'
        for x, y in corners)
    return f"""
  <g id="{uid}">
    <clipPath id="{uid}-clip"><path d="{dia}"/></clipPath>
    <path d="{dia}" fill="url(#cloth)" stroke="#808080" stroke-width="3.5" stroke-linejoin="round"/>
    <g clip-path="url(#{uid}-clip)">
      {''.join(dots)}
      <path d="M400 252 L636 496 L400 748 L164 496 Z" fill="#121212" fill-opacity=".26" stroke="#E4E4E4" stroke-width="3" stroke-dasharray="12 7" opacity=".7"/>
      <path d="M400 286 L602 496 L400 714 L198 496 Z" fill="none" stroke="#BDBDBD" stroke-width="2" opacity=".45"/>
      <path d="M400 496 L688 496 M400 200 L400 800" stroke="#fff" stroke-width="2" opacity=".08"/>
      <path d="M400 200 L112 496 L400 800 L560 646" fill="none" stroke="#fff" stroke-width="5" opacity=".07"/>
    </g>
    {corner_bits}
    <text x="400" y="542" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="118" fill="#F0F0F0" letter-spacing="1">2112</text>
    <path d="M296 560 H504" stroke="#DADADA" stroke-width="5" opacity=".8"/>
    <text x="400" y="594" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="24" letter-spacing="7" fill="#DADADA">РЭЙСИНГ</text>
    <g opacity=".82">
      <path d="M400 316 C414 300 432 300 438 316 C444 332 424 344 400 360 C376 344 356 332 362 316 C368 300 386 300 400 316 Z" fill="#282828" stroke="#C4C4C4" stroke-width="2"/>
    </g>
  </g>"""


def headwear_svg(kind: str) -> str:
    specs = {
        "bandana-dvor": dict(seed=71, ghost="12", bg1="#303030", bg2="#0d0d0d", index=7, ghost_size=540, label="Заглушка: бандана «Двор»"),
        "beanie": dict(seed=82, ghost="12", bg1="#383838", bg2="#101010", index=8, ghost_size=540, label="Заглушка: шапка «Рэйсинг»"),
        "bandana-2112": dict(seed=93, ghost="2112", bg1="#262626", bg2="#0b0b0b", index=9, ghost_size=290, label="Заглушка: бандана «2112»"),
    }[kind]
    if kind == "bandana-dvor":
        art = f'<g transform="translate(0 30)">{bandana_triangle()}</g>'
        cap = 'БАНДАНА / ХЛОПОК 100%'
    elif kind == "bandana-2112":
        art = f'<g transform="translate(0 22)">{bandana_square()}</g>'
        cap = 'БАНДАНА / 70×70 СМ'
    else:
        art = beanie_art()
        cap = 'ШАПКА / ДВОЙНАЯ ВЯЗКА'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="{specs['label']}">
  {bg_layer(ghost=specs['ghost'], seed=specs['seed'], ghost_size=specs['ghost_size'], ghost_y=760, bg1=specs['bg1'], bg2=specs['bg2'])}
  {ground(400, 858 if kind != 'bandana-dvor' else 842, 250, 28, .58)}
  {art}
  <text x="400" y="912" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="17" letter-spacing="5" fill="#B0B0B0" opacity=".68">{cap}</text>
  {overlay(specs['index'], seed=specs['seed'])}
</svg>
"""


def beanie_art() -> str:
    uid = "bn"
    crown = "M262 520 C236 384 288 232 400 210 C506 190 566 322 548 520 Z"
    cuff = "M244 500 C322 530 478 530 556 500 L548 636 C470 662 330 662 252 636 Z"
    rib = []
    for i in range(17):
        x = 262 + i * 17.5
        rib.append(f'<path d="M{x:.1f} 512 C{x:.1f} 556 {x:.1f} 596 {x - 2:.1f} 646" fill="none" stroke="#0d0d0d" stroke-width="3" opacity=".5"/>')
    crown_rib = []
    for i in range(12):
        fx = 286 + i * 21
        crown_rib.append(f'<path d="M{fx} 500 C{fx * 0.82 + 400 * 0.18 - 14:.0f} 360 {(fx - 400) * 0.34 + 400:.0f} 282 400 212" fill="none" stroke="#0d0d0d" stroke-width="3" opacity=".38"/>')
    return f"""
  <g id="{uid}">
    <clipPath id="{uid}-crown"><path d="{crown}"/></clipPath>
    <clipPath id="{uid}-cuff"><path d="{cuff}"/></clipPath>
    <path d="{crown}" fill="url(#cloth)" stroke="#808080" stroke-width="3.5" stroke-linejoin="round"/>
    <g clip-path="url(#{uid}-crown)">
      {''.join(crown_rib)}
      <path d="M300 430 C340 400 460 400 500 430" fill="none" stroke="#DADADA" stroke-width="5" stroke-dasharray="4 9" opacity=".55"/>
      <path d="M280 470 C340 446 460 446 522 470" fill="none" stroke="#DADADA" stroke-width="5" stroke-dasharray="4 9" opacity=".55"/>
      <path d="M290 300 C330 240 450 220 510 270" fill="none" stroke="#bdbdbd" stroke-width="4" opacity=".18"/>
    </g>
    <path d="{cuff}" fill="url(#cloth2)" stroke="#888" stroke-width="3.5" stroke-linejoin="round"/>
    <g clip-path="url(#{uid}-cuff)">
      {''.join(rib)}
      <path d="M252 618 C328 644 472 644 548 618" fill="none" stroke="#E4E4E4" stroke-width="6" stroke-dasharray="5 8" opacity=".68"/>
      <path d="M262 524 C336 548 464 548 538 524" fill="none" stroke="#0c0c0c" stroke-width="7" opacity=".35"/>
    </g>
    <text x="400" y="610" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="90" fill="#F0F0F0" letter-spacing="3">12</text>
    <rect x="344" y="624" width="112" height="5" fill="#E4E4E4" opacity=".82"/>
    <!-- маленькая бирка -->
    <rect x="524" y="540" width="44" height="26" rx="3" fill="#1a1a1a" stroke="#9a9a9a" stroke-width="2" transform="rotate(9 546 553)"/>
    <text x="546" y="559" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="13" fill="#DADADA" transform="rotate(9 546 553)">12R</text>
    <path d="M396 206 C398 184 402 168 410 152 C418 170 422 188 422 208 Z" fill="url(#cloth2)" stroke="#808080" stroke-width="3"/>
  </g>"""


# --------------------------------------------------------------------------- #
#  ACCESSORIES: BELTS, GLOVES
# --------------------------------------------------------------------------- #
def belt_12() -> str:
    uid = "b12"
    return f"""
  <g id="{uid}">
    <!-- хвост ремня -->
    <path d="M598 548 C652 590 680 660 676 740 C672 800 650 846 620 884 L566 854 C598 812 614 766 616 720 C618 662 596 614 552 586 Z" fill="url(#cloth2)" stroke="#7e7e7e" stroke-width="3.5"/>
    <path d="M650 630 C664 690 660 774 616 848" fill="none" stroke="#BDBDBD" stroke-width="2.5" stroke-dasharray="8 6" opacity=".55"/>
    <path d="M660 664 C668 712 656 780 624 828" fill="none" stroke="#BDBDBD" stroke-width="2.5" stroke-dasharray="8 6" opacity=".4"/>
    <g fill="#0d0d0d" stroke="#8f8f8f" stroke-width="2">
      <ellipse cx="656" cy="704" rx="7" ry="12" transform="rotate(-12 656 704)"/>
      <ellipse cx="654" cy="748" rx="7" ry="12" transform="rotate(-14 654 748)"/>
      <ellipse cx="646" cy="792" rx="7" ry="12" transform="rotate(-20 646 792)"/>
      <ellipse cx="632" cy="834" rx="7" ry="12" transform="rotate(-30 632 834)"/>
    </g>
    <!-- кольцо ремня -->
    <ellipse cx="400" cy="468" rx="220" ry="138" fill="none" stroke="#171717" stroke-width="72" opacity=".7"/>
    <ellipse cx="400" cy="462" rx="220" ry="138" fill="none" stroke="#3b3b3b" stroke-width="66"/>
    <ellipse cx="400" cy="462" rx="220" ry="138" fill="none" stroke="#5b5b5b" stroke-width="46"/>
    <ellipse cx="400" cy="462" rx="220" ry="138" fill="none" stroke="#9d9d9d" stroke-width="2.4" stroke-dasharray="8 6" opacity=".6"/>
    <ellipse cx="400" cy="462" rx="220" ry="138" fill="none" stroke="#c8c8c8" stroke-width="5" stroke-dasharray="180 700" stroke-dashoffset="-40" opacity=".35"/>
    <!-- пряжка -->
    <g transform="rotate(-2 400 614)">
      <rect x="294" y="540" width="212" height="150" rx="22" fill="#0b0b0b" opacity=".55"/>
      <rect x="296" y="532" width="208" height="148" rx="20" fill="url(#metal)" stroke="#EDEDED" stroke-width="3"/>
      <rect x="314" y="550" width="172" height="112" rx="11" fill="none" stroke="#3a3a3a" stroke-width="3"/>
      <path d="M300 566 C300 548 312 536 330 534 L470 534" fill="none" stroke="#FFFFFF" stroke-width="4" opacity=".7"/>
      <text x="400" y="640" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="96" fill="#1f1f1f" letter-spacing="2">12</text>
      <text x="330" y="606" font-family="Arial, sans-serif" font-weight="700" font-size="12" fill="#444" letter-spacing="2">12R</text>
      <circle cx="330" cy="660" r="5" fill="#2b2b2b"/><circle cx="470" cy="660" r="5" fill="#2b2b2b"/>
      <path d="M500 606 H560" stroke="#d6d6d6" stroke-width="11" stroke-linecap="round"/>
      <path d="M500 606 H560" stroke="#5c5c5c" stroke-width="4" stroke-linecap="round"/>
    </g>
  </g>"""


def belt_garage() -> str:
    uid = "bg"
    strap = "M156 404 C246 318 362 330 430 438 C494 542 592 596 690 522"
    return f"""
  <g id="{uid}">
    <!-- тень ремня -->
    <path d="{strap}" fill="none" stroke="#000" stroke-width="86" stroke-linecap="butt" opacity=".38" transform="translate(8 14)"/>
    <!-- ремень -->
    <path d="{strap}" fill="none" stroke="#161616" stroke-width="80" stroke-linecap="butt"/>
    <path d="{strap}" fill="none" stroke="#303030" stroke-width="70" stroke-linecap="butt"/>
    <path d="{strap}" fill="none" stroke="#4a4a4a" stroke-width="28" stroke-linecap="butt" opacity=".45"/>
    <path d="{strap}" fill="none" stroke="#B0B0B0" stroke-width="2.6" stroke-dasharray="9 7" opacity=".65" transform="translate(-24 -8)"/>
    <path d="{strap}" fill="none" stroke="#B0B0B0" stroke-width="2.6" stroke-dasharray="9 7" opacity=".5" transform="translate(24 8)"/>
    <!-- тиснение 2112 -->
    <g transform="translate(420 488) rotate(42)">
      <text x="0" y="0" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="54" fill="#A6A6A6" opacity=".7" letter-spacing="2">2112</text>
    </g>
    <g transform="translate(268 390) rotate(-30)">
      <text x="0" y="0" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="16" letter-spacing="4" fill="#BDBDBD" opacity=".65">12R / GARAGE</text>
    </g>
    <!-- дырки -->
    <g fill="#0d0d0d" stroke="#9a9a9a" stroke-width="2">
      <ellipse cx="592" cy="558" rx="7" ry="12" transform="rotate(22 592 558)"/>
      <ellipse cx="623" cy="552" rx="7" ry="12" transform="rotate(22 623 552)"/>
      <ellipse cx="653" cy="539" rx="7" ry="12" transform="rotate(22 653 539)"/>
    </g>
    <!-- пряжка слева -->
    <g transform="translate(152 400) rotate(-30)">
      <rect x="-88" y="-68" width="176" height="136" rx="20" fill="url(#metal)" stroke="#EDEDED" stroke-width="3"/>
      <rect x="-70" y="-50" width="140" height="100" rx="10" fill="none" stroke="#3a3a3a" stroke-width="3"/>
      <text x="0" y="24" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="68" fill="#202020" letter-spacing="1">12</text>
      <path d="M88 0 H154" stroke="#DADADA" stroke-width="11" stroke-linecap="round"/>
      <path d="M88 0 H154" stroke="#5c5c5c" stroke-width="4" stroke-linecap="round"/>
      <circle cx="-55" cy="38" r="4.5" fill="#2b2b2b"/><circle cx="55" cy="38" r="4.5" fill="#2b2b2b"/>
    </g>
    <!-- кончик ремня -->
    <path d="M686 524 L724 500 L748 540 L712 566 Z" fill="#2b2b2b" stroke="#7e7e7e" stroke-width="3"/>
  </g>"""


def glove_shape(uid: str, fix_text: bool = False) -> str:
    print_group = """
    <text x="101" y="278" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="84" fill="#F0F0F0" letter-spacing="2">12</text>
    <rect x="68" y="292" width="66" height="5" fill="#E4E4E4" opacity=".82"/>
    <rect x="158" y="338" width="28" height="20" rx="3" fill="#141414" stroke="#9a9a9a" stroke-width="2"/>
    <text x="172" y="353" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="10" fill="#DADADA">12R</text>"""
    if fix_text:
        # Вторую перчатку мы зеркалим снаружи; этот блок возвращает принту читаемый вид.
        print_group = f'<g transform="translate(202 0) scale(-1 1)">{print_group}</g>'
    return f"""
  <g id="{uid}-glove">
    <clipPath id="{uid}-cuff"><rect x="24" y="326" width="152" height="108" rx="14"/></clipPath>
    <!-- пальцы -->
    <rect x="14" y="46" width="38" height="160" rx="19" fill="url(#cloth)" stroke="#8a8a8a" stroke-width="3"/>
    <rect x="56" y="18" width="39" height="190" rx="19.5" fill="url(#cloth)" stroke="#8a8a8a" stroke-width="3"/>
    <rect x="99" y="30" width="39" height="180" rx="19.5" fill="url(#cloth)" stroke="#8a8a8a" stroke-width="3"/>
    <rect x="142" y="62" width="38" height="150" rx="19" fill="url(#cloth)" stroke="#8a8a8a" stroke-width="3"/>
    <!-- большой палец -->
    <g transform="rotate(32 36 232)">
      <rect x="-22" y="150" width="58" height="134" rx="29" fill="url(#cloth2)" stroke="#8a8a8a" stroke-width="3"/>
      <path d="M-8 186 C2 206 4 232 0 256" fill="none" stroke="#a8a8a8" stroke-width="2" opacity=".4"/>
    </g>
    <!-- ладонь -->
    <path d="M8 148 C4 124 20 112 38 122 L46 138 L148 138 L162 132 C184 140 196 176 196 220 L192 344 L10 344 L2 250 C-2 210 2 172 8 148 Z" fill="url(#cloth)" stroke="#8a8a8a" stroke-width="3.2" stroke-linejoin="round"/>
    <!-- швы -->
    <path d="M44 140 C42 180 40 208 38 240 M158 142 C160 180 164 212 168 244" fill="none" stroke="#0e0e0e" stroke-width="3" opacity=".45"/>
    <path d="M24 184 C60 172 140 172 178 184" fill="none" stroke="#b0b0b0" stroke-width="2.4" opacity=".32"/>
    <!-- принт -->
    {print_group}
    <!-- отражатель -->
    <rect x="7" y="310" width="185" height="12" fill="#E4E4E4" opacity=".9"/>
    <!-- манжета -->
    <rect x="24" y="326" width="152" height="108" rx="14" fill="url(#cloth2)" stroke="#888" stroke-width="3.2"/>
    <g clip-path="url(#{uid}-cuff)">{rib_lines(38, 170, 330, 432, 11, "#b0b0b0", .32, 1.6)}</g>
  </g>"""


def accessories_svg(kind: str) -> str:
    specs = {
        "belt-12": dict(seed=101, ghost="12", bg1="#323232", bg2="#0d0d0d", index=10, ghost_size=540, label="Заглушка: ремень «12»"),
        "gloves": dict(seed=112, ghost="2112", bg1="#2a2a2a", bg2="#0c0c0c", index=11, ghost_size=290, label="Заглушка: перчатки «Зима»"),
        "belt-garage": dict(seed=123, ghost="12", bg1="#363636", bg2="#101010", index=12, ghost_size=540, label="Заглушка: ремень «Гараж»"),
    }[kind]
    if kind == "belt-12":
        art = f'<g transform="translate(0 32) scale(1)">{belt_12()}</g>'
        cap = 'РЕМЕНЬ / КОЖА · ПРЯЖКА 12'
    elif kind == "gloves":
        art = f"""
    <g transform="translate(-10 22) scale(0.97)">{glove_shape('g1')}</g>
    <g transform="translate(810 22) scale(-0.97 0.97)">{glove_shape('g2', fix_text=True)}</g>"""
        cap = 'ПЕРЧАТКИ / УТЕПЛЁННЫЕ'
    else:
        art = f'<g transform="translate(0 60) scale(1)">{belt_garage()}</g>'
        cap = 'РЕМЕНЬ / КОЖА · ФУРНИТУРА ГРАФИТ'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="{specs['label']}">
  {bg_layer(ghost=specs['ghost'], seed=specs['seed'], ghost_size=specs['ghost_size'], ghost_y=760, bg1=specs['bg1'], bg2=specs['bg2'])}
  {ground(400, 886, 300, 28, .6)}
  {art}
  <text x="400" y="912" text-anchor="middle" font-family="'Arial Narrow', Arial, sans-serif" font-weight="700" font-size="17" letter-spacing="5" fill="#B0B0B0" opacity=".68">{cap}</text>
  {overlay(specs['index'], seed=specs['seed'])}
</svg>
"""


# --------------------------------------------------------------------------- #
#  LOOKBOOK PLACEHOLDERS
# --------------------------------------------------------------------------- #
def look_svg(n: int) -> str:
    """Атмосферные обложки лукбука: крупный образ + графика двора."""
    specs = {
        1: dict(seed=201, bg1="#262626", bg2="#090909", ghost="01", caption="НОЧНАЯ СМЕНА", img="puffer", light="/img/hero-2112.jpg"),
        2: dict(seed=202, bg1="#2e2e2e", bg2="#0c0c0c", ghost="02", caption="ПО ПОЛОСЕ", img="suit2112", light="/img/hero-2112.jpg"),
        3: dict(seed=203, bg1="#232323", bg2="#080808", ghost="03", caption="СВОИ", img="suitdvor", light="/img/garage.jpg"),
        4: dict(seed=204, bg1="#303030", bg2="#0d0d0d", ghost="04", caption="БЕТОН", img="pufferback", light="/img/garage.jpg"),
    }[n]
    # фон: панельный двор, фонарь, снег
    rnd = random.Random(specs["seed"])
    windows = []
    for bx in (38, 566):
        for row in range(9):
            for col in range(4):
                if rnd.random() > 0.32:
                    wx = bx + col * 38 + 8
                    wy = 172 + row * 58 + 8
                    op = rnd.choice([0.22, 0.32, 0.46, 0.6])
                    windows.append(f'<rect x="{wx}" y="{wy}" width="22" height="30" fill="#DADADA" opacity="{op}"/>')
    snow = "".join(
        f'<circle cx="{rnd.randint(20, 780)}" cy="{rnd.randint(40, 900)}" r="{rnd.choice([1, 1, 2, 2, 3])}" fill="#E8E8E8" opacity="{rnd.uniform(.18, .55):.2f}"/>'
        for _ in range(90))
    building_lines = ""
    for x in range(38, 562, 38):
        building_lines += f'<path d="M{x} 150 V740" stroke="#6a6a6a" stroke-width="1" opacity=".22"/>'
    for y in range(150, 741, 58):
        building_lines += f'<path d="M38 {y} H558 M566 {y} H784" stroke="#6a6a6a" stroke-width="1" opacity=".2"/>'

    if specs["img"] == "puffer":
        figure = f'<g transform="translate(84 116) scale(0.82)">{puffer_front("noch")}</g>'
    elif specs["img"] == "pufferback":
        figure = f'<g transform="translate(74 128) scale(0.84)">{puffer_back()}</g>'
    elif specs["img"] == "suit2112":
        figure = (f'<g transform="translate(78 122) scale(0.79)">{hoodie_back(uid="lk2")}</g>'
                  f'<g transform="translate(452 372) scale(0.42)">{pants_group("2112", uid="lk2p")}</g>')
    else:
        figure = (f'<g transform="translate(66 120) scale(0.82)">{hoodie_front("dvor", uid="lk3")}</g>'
                  f'<g transform="translate(450 380) scale(0.42)">{pants_group("dvor", uid="lk3p")}</g>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="Заглушка лукбука: {specs['caption']}">
  {defs(seed=specs['seed'], bg1=specs['bg1'], bg2=specs['bg2'])}
  <rect width="800" height="1000" fill="url(#bg)"/>
  <!-- панельки -->
  <g>
    <rect x="38" y="132" width="520" height="620" fill="#191919" stroke="#3f3f3f" stroke-width="2"/>
    <rect x="566" y="182" width="218" height="570" fill="#141414" stroke="#3a3a3a" stroke-width="2"/>
    {building_lines}
    {''.join(windows)}
    <path d="M300 132 V752 M566 470 H784" stroke="#555" stroke-width="2" opacity=".45"/>
  </g>
  <!-- фонарь -->
  <g opacity=".8">
    <path d="M640 112 V352" stroke="#8a8a8a" stroke-width="5"/>
    <path d="M612 112 H676" stroke="#8a8a8a" stroke-width="5"/>
    <ellipse cx="612" cy="124" rx="26" ry="11" fill="#EDEDED"/>
    <path d="M606 126 L500 760 L732 760 L622 126 Z" fill="#E8E8E8" opacity=".07"/>
    <ellipse cx="612" cy="124" rx="72" ry="48" fill="#E8E8E8" opacity=".16" filter="url(#soft)"/>
  </g>
  <!-- земля -->
  <path d="M0 744 C180 724 300 742 420 738 C560 734 680 720 800 742 V1000 H0 Z" fill="#0d0d0d"/>
  <path d="M0 760 C200 746 380 756 800 754" fill="none" stroke="#6a6a6a" stroke-width="2" opacity=".45"/>
  <ellipse cx="404" cy="888" rx="286" ry="36" fill="#000" opacity=".65" filter="url(#soft)"/>
  <!-- гигантский номер-фон -->
  <text x="410" y="720" text-anchor="middle" font-family="Impact, 'Arial Narrow', Arial, sans-serif" font-size="520" fill="#F2F2F2" fill-opacity=".04" stroke="#F2F2F2" stroke-opacity=".12" stroke-width="2">12</text>
  <!-- скоростные полосы -->
  <g opacity=".65">
    <path d="M0 804 L172 804 L136 840 L0 840 Z" fill="#3A3A3A"/>
    <path d="M0 848 L156 848 L120 866 L0 866 Z" fill="#B0B0B0" opacity=".55"/>
    <path d="M0 874 L112 874 L90 884 L0 884 Z" fill="#3A3A3A"/>
  </g>
  {figure}
  {snow}
  <rect width="800" height="1000" fill="url(#vignette)"/>
  <rect width="800" height="1000" fill="#808080" filter="url(#noise)" opacity=".2" style="mix-blend-mode:overlay"/>
</svg>
"""


# --------------------------------------------------------------------------- #
#  FAVICON
# --------------------------------------------------------------------------- #
FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="8" fill="#0A0A0A"/>
  <rect x="5" y="5" width="54" height="54" rx="4" fill="none" stroke="#3A3A3A" stroke-width="2"/>
  <g transform="translate(8 8) skewX(-8)">
    <mask id="m">
      <rect x="-10" y="-10" width="90" height="90" fill="#fff"/>
      <rect x="21" y="33" width="20" height="3.5" fill="#000"/>
      <rect x="43" y="4" width="3.5" height="16" fill="#000"/>
      <rect x="34" y="28" width="11" height="3.5" fill="#000"/>
    </mask>
    <g mask="url(#m)" fill="#F2F2F2">
      <path d="M8 17 L21 6 H34 V50 H23 V21 L8 27 Z"/>
      <path d="M38 6 H58 V33 L46 36 V43 H58 V50 H38 V30 H50 V16 H38 Z"/>
    </g>
  </g>
  <g fill="#F2F2F2">
    <rect x="48" y="46" width="5" height="5"/><rect x="58" y="46" width="5" height="5"/>
    <rect x="53" y="51" width="5" height="5"/><rect x="48" y="56" width="5" height="5"/><rect x="58" y="56" width="5" height="5"/>
  </g>
</svg>
"""


def main() -> None:
    files: dict[str, str] = {
        "product-suit-dvor.svg": suit_svg("dvor"),
        "product-suit-2112.svg": suit_svg("2112"),
        "product-suit-garage.svg": suit_svg("garage"),
        "product-puffer-noch.svg": puffer_svg("noch"),
        "product-puffer-dym.svg": puffer_svg("dym"),
        "product-puffer-beton.svg": puffer_svg("beton"),
        "product-bandana-dvor.svg": headwear_svg("bandana-dvor"),
        "product-beanie.svg": headwear_svg("beanie"),
        "product-bandana-2112.svg": headwear_svg("bandana-2112"),
        "product-belt-12.svg": accessories_svg("belt-12"),
        "product-gloves.svg": accessories_svg("gloves"),
        "product-belt-garage.svg": accessories_svg("belt-garage"),
    }
    for i in range(1, 5):
        files[f"look-{i}.svg"] = look_svg(i)

    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(content)

    with open(os.path.join(ROOT, "assets", "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write(FAVICON)
    print(f"done: {len(files)} svg + favicon")


if __name__ == "__main__":
    main()
