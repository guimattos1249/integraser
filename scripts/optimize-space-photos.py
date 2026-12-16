from pathlib import Path

from PIL import Image, ImageOps


ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
PHOTO_NUMBERS = ("03", "04")
WIDTHS = (543, 1200)


for number in PHOTO_NUMBERS:
    source_path = ASSETS_DIR / f"sala {number}.jfif"

    with Image.open(source_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
        icc_profile = source.info.get("icc_profile")

        for width in WIDTHS:
            resized = (
                image
                if width == image.width
                else image.resize(
                    (width, round(image.height * width / image.width)),
                    Image.Resampling.LANCZOS,
                )
            )
            color_options = {"icc_profile": icc_profile} if icc_profile else {}

            resized.save(
                ASSETS_DIR / f"sala-{number}-{width}.webp",
                "WEBP",
                quality=84,
                method=6,
                **color_options,
            )
            resized.save(
                ASSETS_DIR / f"sala-{number}-{width}.avif",
                "AVIF",
                quality=65,
                speed=6,
                **color_options,
            )
