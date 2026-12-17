"""Profilbilder (2.5, Issue #13).

Das hochgeladene Bild wird gedreht wie in den EXIF-Daten angegeben, mittig
quadratisch zugeschnitten und auf 256×256 Pixel als JPEG verkleinert. Es liegt
in der Datenbank (users.avatar) und ist damit automatisch in jedem Backup.
Pillow ist schon über reportlab installiert.
"""
import io

from PIL import Image, ImageOps, UnidentifiedImageError

MAX_UPLOAD_BYTES = 10 * 1024 * 1024
SIZE = 256
ALLOWED_FORMATS = {"JPEG", "PNG", "GIF", "WEBP"}


class AvatarError(ValueError):
    """Meldungs-Kennung für MESSAGES in main.py."""


def process(data: bytes) -> bytes:
    if not data:
        raise AvatarError("avatar_missing")
    if len(data) > MAX_UPLOAD_BYTES:
        raise AvatarError("avatar_too_big")
    try:
        img = Image.open(io.BytesIO(data))
        if img.format not in ALLOWED_FORMATS:
            raise AvatarError("avatar_type")
        img.seek(0)
        img = ImageOps.exif_transpose(img)
        img = ImageOps.fit(img.convert("RGB"), (SIZE, SIZE), Image.LANCZOS)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise AvatarError("avatar_type")
    out = io.BytesIO()
    img.save(out, "JPEG", quality=85, optimize=True)
    return out.getvalue()
