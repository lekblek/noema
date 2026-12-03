"""Rebuild Noema's first-party cover and launcher art with Pillow."""

import json
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw

MOBILE = Path(__file__).resolve().parents[1]
ANDROID = MOBILE / "android/app/src/main/res"
IOS = MOBILE / "ios/Runner/Assets.xcassets/AppIcon.appiconset"
OBSIDIAN = "#121412"
SAGE = "#2e4035"
IVORY = "#d3e8d8"
SAND = "#dCC3a0"


def emblem(
    draw: ImageDraw.ImageDraw, x: int, y: int, scale: float, ink: str, axis: str
) -> None:
    radius = 22 * scale
    box = (x - radius, y - radius, x + radius, y + radius)
    draw.ellipse(box, outline=ink, width=max(1, round(1.25 * scale)))
    for segment in range(14):
        start = segment * 5 / 11
        end = min(start + 2 / 11, 2 * pi)
        points = [
            (x + 11 * scale * cos(angle), y + 11 * scale * sin(angle))
            for angle in (start + (end - start) * step / 8 for step in range(9))
        ]
        if start < end:
            draw.line(points, fill=ink, width=max(1, round(1.25 * scale)))
    draw.line(
        (x, y - 28 * scale, x, y + 28 * scale),
        fill=axis,
        width=max(1, round(1.25 * scale)),
    )


def save(image: Image.Image, path: Path, size: tuple[int, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.resize(size, Image.Resampling.LANCZOS).save(path, optimize=True)


def main() -> None:
    cover = Image.new("RGB", (960, 960), OBSIDIAN)
    draw = ImageDraw.Draw(cover)
    draw.rounded_rectangle((36, 36, 924, 924), radius=52, fill=SAGE)
    draw.ellipse((264, 264, 696, 696), outline=SAND, width=3)
    emblem(draw, 480, 480, 6, IVORY, "#879e8d")
    save(cover, MOBILE / "assets/images/cover_fallback.png", (480, 480))

    icon = Image.new("RGB", (1024, 1024), OBSIDIAN)
    paint = ImageDraw.Draw(icon)
    paint.ellipse((160, 160, 864, 864), fill=SAGE)
    emblem(paint, 512, 512, 10, IVORY, "#879e8d")
    for density, dimension in (
        ("mdpi", 48),
        ("hdpi", 72),
        ("xhdpi", 96),
        ("xxhdpi", 144),
        ("xxxhdpi", 192),
    ):
        save(
            icon, ANDROID / f"mipmap-{density}/ic_launcher.png", (dimension, dimension)
        )

    foreground = Image.new("RGBA", (432, 432))
    emblem(ImageDraw.Draw(foreground), 216, 216, 4.2, IVORY, "#879e8d")
    save(foreground, ANDROID / "drawable-nodpi/ic_launcher_foreground.png", (432, 432))

    icon.save(
        MOBILE / "windows/runner/resources/app_icon.ico",
        sizes=[(size, size) for size in (16, 24, 32, 48, 64, 128, 256)],
    )

    contents = json.loads((IOS / "Contents.json").read_text(encoding="utf-8"))
    for entry in contents["images"]:
        if "filename" in entry:
            size = round(float(entry["size"].split("x")[0]) * int(entry["scale"][0]))
            save(icon, IOS / entry["filename"], (size, size))


if __name__ == "__main__":
    main()
