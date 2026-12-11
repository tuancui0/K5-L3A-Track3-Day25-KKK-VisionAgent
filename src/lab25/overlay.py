"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = box
    return [int(round(x1 * img_w / 1000)), int(round(y1 * img_h / 1000)),
            int(round(x2 * img_w / 1000)), int(round(y2 * img_h / 1000))]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as im0:
        im = ImageOps.exif_transpose(im0).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, min(w, h) // 200)
    font = ImageFont.load_default(size=max(12, min(w, h) // 35))
    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        x2, y2 = max(x2, x1), max(y2, y1)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        # GOLD đặt phía trên box, PRED phía dưới để hai nhãn không đè nhau
        left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
        tw, th = right - left, bottom - top
        ty = max(0, y1 - th - 6) if label == "GOLD" else min(h - th - 6, y2 + 2)
        tx = min(max(0, x1), max(0, w - tw - 6))
        draw.rectangle([tx, ty, tx + tw + 6, ty + th + 6], fill=color)
        draw.text((tx + 3 - left, ty + 3 - top), label, fill=(255, 255, 255), font=font)
    if caption:
        left, top, right, bottom = draw.textbbox((0, 0), caption, font=font)
        draw.rectangle([0, 0, right - left + 8, bottom - top + 8], fill=(0, 0, 0))
        draw.text((4 - left, 4 - top), caption, fill=(255, 255, 255), font=font)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, format="PNG")
    return out_path
