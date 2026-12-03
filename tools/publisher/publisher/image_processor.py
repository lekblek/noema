import warnings
from pathlib import Path

from PIL import Image, ImageOps

from publisher.errors import PublisherError

FORMATS = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP"}
PIL_FORMATS = tuple(dict.fromkeys(FORMATS.values()))
MIN_DIMENSION = 600
MAX_PIXELS = 25_000_000
OUTPUT_SIZE = (800, 800)


def open_verified(source: Path) -> Image.Image:
    result: Image.Image | None = None
    try:
        with warnings.catch_warnings(), source.open("rb") as stream:
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(stream, formats=PIL_FORMATS) as probe:
                if probe.format != FORMATS.get(source.suffix.lower()):
                    raise PublisherError("Le format réel de la couverture contredit son extension.")
                if min(probe.size) < MIN_DIMENSION or probe.width * probe.height > MAX_PIXELS:
                    raise PublisherError(
                        "La couverture doit mesurer au moins 600 × 600 pixels "
                        "et compter au plus 25 millions de pixels."
                    )
                if getattr(probe, "n_frames", 1) != 1:
                    raise PublisherError("Les couvertures animées sont interdites.")
                probe.verify()
            # Reopen the decoder on the same handle so verification and loading see one file.
            stream.seek(0)
            with Image.open(stream, formats=PIL_FORMATS) as image:
                result = ImageOps.exif_transpose(image)
                result.load()
                return result
    except (
        OSError,
        ValueError,
        SyntaxError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
    ) as error:
        if result is not None:
            result.close()
        raise PublisherError("Couverture illisible, corrompue ou trop grande.") from error


def validate_cover(source: Path) -> tuple[int, int]:
    with open_verified(source) as image:
        return image.size


def process_cover(source: Path, target: Path) -> int:
    with open_verified(source) as image:
        mode = "RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB"
        with (
            image.convert(mode) as pixels,
            ImageOps.fit(
                pixels,
                OUTPUT_SIZE,
                Image.Resampling.LANCZOS,
            ) as cover,
            target.open("xb") as output,
        ):
            cover.info.clear()
            cover.save(output, format="WEBP", quality=85)
    with Image.open(target, formats=["WEBP"]) as produced:
        produced.load()
        if produced.size != OUTPUT_SIZE or any(
            key in produced.info for key in ("exif", "icc_profile", "xmp")
        ):
            raise PublisherError("Couverture WebP produite non conforme.", 4)
    return target.stat().st_size
