"""Собирает ч/б атмосферные фото для лендинга «12-ЫЙ РЭЙСИНГ»
из исходников в assets/_src (CC0-фото Lada 2112 с Wikimedia Commons).

Запуск:  python tools/process_photos.py
Результат: assets/img/hero-2112.jpg, garage.jpg, manifest-1.jpg, og-cover.jpg
"""
from __future__ import annotations

import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "_src")
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

random.seed(12)


def bw(img: Image.Image, contrast: float = 1.3, brightness: float = 0.82) -> Image.Image:
    img = ImageOps.grayscale(img).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Brightness(img).enhance(brightness)
    return img


def add_grain(img: Image.Image, sigma: float = 24, opacity: float = 0.22) -> Image.Image:
    noise = Image.effect_noise(img.size, sigma).convert("RGB")
    return Image.blend(img, Image.blend(img, noise, 0.5), opacity)


def add_vignette(img: Image.Image, strength: float = 0.75, power: float = 1.7) -> Image.Image:
    w, h = img.size
    grad = Image.radial_gradient("L").resize((w, h), Image.Resampling.BICUBIC)
    # radial_gradient: 0 в центре, 255 по краям
    mask = grad.point(lambda x: int((x / 255.0) ** power * 255 * strength))
    black = Image.new("RGB", img.size, (3, 3, 3))
    return Image.composite(black, img, mask)


def add_smoke(img: Image.Image, blobs: list[tuple[int, int, int, int, int]]) -> Image.Image:
    """blobs: (center_x, center_y, radius_x, radius_y, alpha 0..255) в долях от размера."""
    w, h = img.size
    layer = Image.new("L", (w, h), 0)
    for fx, fy, rx, ry, a in blobs:
        cx, cy = int(fx * w), int(fy * h)
        rxx, ryy = int(rx * w), int(ry * h)
        blob = Image.new("L", (w, h), 0)
        ImageDraw.Draw(blob).ellipse((cx - rxx, cy - ryy, cx + rxx, cy + ryy), fill=a)
        blob = blob.filter(ImageFilter.GaussianBlur(int(min(rxx, ryy) * 0.55)))
        layer = ImageChops.lighter(layer, blob)
    layer = layer.filter(ImageFilter.GaussianBlur(int(w * 0.012)))
    smoke = Image.new("RGB", (w, h), (205, 205, 205))
    return Image.composite(smoke, img, layer)


def add_glow(img: Image.Image, points: list[tuple[float, float, float, int]]) -> Image.Image:
    """Мягкое свечение фар/фонарей. points: (fx, fy, radius_frac, alpha)."""
    w, h = img.size
    mask = Image.new("L", (w, h), 0)
    for fx, fy, r, a in points:
        cx, cy, rr = int(fx * w), int(fy * h), int(r * w)
        blob = Image.new("L", (w, h), 0)
        ImageDraw.Draw(blob).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=a)
        blob = blob.filter(ImageFilter.GaussianBlur(rr // 2))
        mask = ImageChops.lighter(mask, blob)
    light = Image.new("RGB", (w, h), (245, 245, 245))
    return Image.composite(light, img, mask)


def add_snow(img: Image.Image, count: int = 140, seed: int = 12) -> Image.Image:
    rnd = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = img.size
    for _ in range(count):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        r = rnd.choice([1, 1, 1, 2, 2, 3])
        a = rnd.randint(40, 150)
        if r > 2:
            d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 240, 240, a // 2))
            d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=(240, 240, 240, a))
        else:
            d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 240, 240, a))
    layer = layer.filter(ImageFilter.GaussianBlur(0.7))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def load(name: str) -> Image.Image:
    return Image.open(os.path.join(SRC, name)).convert("RGB")


def make_hero() -> None:
    """Зад двенашки в ночном дворе. Кадр зеркалим: машина выезжает из тени справа."""
    im = ImageOps.mirror(load("lada-3.jpg"))
    # Полный кадр 1920x1309 -> 1321x900, ставим к правому краю, слева — темнота.
    h = 900
    w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (1600, 900), (7, 7, 7))
    ox = 1600 - w
    # фон слева: размытый увеличенный кусок кадра, почти чёрный
    under = im.crop((0, 0, 700, h)).resize((ox + 500, 900), Image.Resampling.BICUBIC)
    under = under.filter(ImageFilter.GaussianBlur(36))
    under = ImageEnhance.Brightness(under).enhance(0.28)
    canvas.paste(under, (-120, 0))
    canvas.paste(im, (ox, 0))
    # плавно растворяем левый край фото в темноте
    fade = Image.new("L", (1600, 900), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(ox - 170, ox + 260):
        v = int(255 * max(0.0, min(1.0, (x - (ox - 170)) / 430.0)))
        fd.line((x, 0, x, 900), fill=v)
    fd.rectangle((ox + 260, 0, 1600, 900), fill=255)
    black = Image.new("RGB", (1600, 900), (7, 7, 7))
    canvas = Image.composite(canvas, black, fade)
    # низ и верх — в тень
    shade = Image.new("L", (1600, 900), 0)
    sd = ImageDraw.Draw(shade)
    for y in range(0, 230):
        sd.line((0, y, 1600, y), fill=int(255 * (1 - y / 230) * 0.55))
    for y in range(620, 900):
        sd.line((0, y, 1600, y), fill=int(255 * ((y - 620) / 280) * 0.78))
    canvas = Image.composite(Image.new("RGB", (1600, 900), (5, 5, 5)), canvas, shade)

    canvas = bw(canvas, contrast=1.36, brightness=0.78)

    # Возвращаем шильдики в читаемый вид: после зеркалирования надписи LADA 112 и 1.6i
    # зеркалятся, поэтому берём их из исходного (неотзеркаленного) кадра и кладём поверх.
    orig = load("lada-3.jpg")
    s = 900 / orig.height
    orig_bw = bw(orig, contrast=1.36, brightness=0.78)
    for box, center in [((158, 506, 372, 588), (1420, 376)), ((798, 546, 936, 606), (1004, 402))]:
        patch = orig_bw.crop(box)
        patch = patch.resize((max(1, int(patch.width * s)), max(1, int(patch.height * s))), Image.Resampling.LANCZOS)
        px = center[0] - patch.width // 2
        py = center[1] - patch.height // 2
        mask = Image.new("L", patch.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((5, 5, patch.width - 5, patch.height - 5), radius=7, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(4))
        canvas.paste(patch, (px, py), mask)

    # Номер 2112 на номерной табличке (лёгкий наклон по перспективе кузова)
    plate_layer = Image.new("RGBA", (320, 110), (0, 0, 0, 0))
    pd = ImageDraw.Draw(plate_layer)
    try:
        plate_font = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 62)
        region_font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
    except OSError:
        plate_font = region_font = ImageFont.load_default()
    plate_text = "2112"
    tw = pd.textlength(plate_text, font=plate_font)
    pd.text(((320 - tw) / 2 - 14, 18), plate_text, font=plate_font, fill=(26, 26, 26, 235))
    pd.text((292, 28), "12", font=region_font, fill=(26, 26, 26, 225))
    plate_layer = plate_layer.rotate(-6.2, expand=True, resample=Image.Resampling.BICUBIC)
    plate_layer = plate_layer.resize((int(plate_layer.width * 0.66), int(plate_layer.height * 0.66)), Image.Resampling.LANCZOS)
    canvas.paste(plate_layer, (1138, 598), plate_layer)

    # дым из-под колёс и со стороны «выезда»
    canvas = add_smoke(canvas, [
        (0.13, 0.88, 0.24, 0.24, 150),
        (0.29, 0.80, 0.22, 0.20, 115),
        (0.08, 0.68, 0.19, 0.20, 95),
        (0.42, 0.93, 0.22, 0.15, 85),
    ])
    # свет фонарей и блик на асфальте
    canvas = add_glow(canvas, [
        (0.565, 0.50, 0.085, 100),
        (0.925, 0.51, 0.095, 115),
        (0.755, 0.285, 0.075, 62),
        (0.57, 0.80, 0.13, 36),
        (0.94, 0.82, 0.12, 40),
    ])
    canvas = add_snow(canvas, count=110, seed=12)
    canvas = add_grain(canvas, sigma=20, opacity=0.24)
    canvas = add_vignette(canvas, strength=0.86, power=2.1)
    canvas.save(os.path.join(OUT, "hero-2112.jpg"), quality=84, optimize=True, progressive=True)
    # OG-обложка 1200x630
    og = canvas.crop((0, 80, 1600, 920)).resize((1200, 630), Image.Resampling.LANCZOS)
    og.save(os.path.join(OUT, "og-cover.jpg"), quality=82, optimize=True, progressive=True)


def make_garage() -> None:
    """Двенашка у гаража: портретный кадр, тот же приём с дымом и светом."""
    im = load("lada-2.jpg")
    # кроп 4:5 вокруг передней части и фары
    cw, ch = 1020, 1275
    x0, y0 = 860, 0
    crop = im.crop((x0, y0, x0 + cw, min(im.height, y0 + ch)))
    canvas = Image.new("RGB", (cw, ch), (6, 6, 6))
    canvas.paste(crop, (0, ch - crop.height))
    canvas = canvas.resize((1000, 1250), Image.Resampling.LANCZOS)
    canvas = bw(canvas, contrast=1.38, brightness=0.72)
    canvas = add_smoke(canvas, [
        (0.14, 0.68, 0.28, 0.20, 120),
        (0.36, 0.84, 0.30, 0.16, 95),
        (0.82, 0.90, 0.28, 0.18, 100),
        (0.55, 0.96, 0.35, 0.15, 85),
    ])
    canvas = add_glow(canvas, [
        (0.27, 0.57, 0.11, 115),
        (0.62, 0.55, 0.12, 105),
        (0.44, 0.76, 0.2, 30),
    ])
    canvas = add_snow(canvas, count=95, seed=21)
    canvas = add_grain(canvas, sigma=22, opacity=0.25)
    canvas = add_vignette(canvas, strength=0.9, power=2.0)
    canvas.save(os.path.join(OUT, "garage.jpg"), quality=84, optimize=True, progressive=True)


def make_detail() -> None:
    """Деталь для коллажа в манифесте: колесо, арка, асфальт."""
    im = load("lada-2.jpg")
    crop = im.crop((360, 560, 1280, 1262)).resize((920, 1150), Image.Resampling.LANCZOS)
    crop = bw(crop, contrast=1.42, brightness=0.68)
    crop = add_glow(crop, [(0.55, 0.24, 0.18, 42)])
    crop = add_grain(crop, sigma=22, opacity=0.26)
    crop = add_vignette(crop, strength=0.85, power=2.0)
    # 4:5
    crop = ImageOps.fit(crop, (880, 1100), Image.Resampling.LANCZOS)
    crop.save(os.path.join(OUT, "manifest-1.jpg"), quality=83, optimize=True, progressive=True)


if __name__ == "__main__":
    make_hero()
    make_garage()
    make_detail()
    print("done: hero-2112.jpg, garage.jpg, manifest-1.jpg, og-cover.jpg")
