import re
import unicodedata


def slugify(text: str) -> str:
    """Lower-case, hyphen-separated slug of *text*.

    Accented characters are transliterated to their ASCII base letter before
    tokenisation, so ``é`` becomes ``e`` rather than being dropped.
    """
    # Decompose accented characters (NFD) then discard the combining marks,
    # leaving only the base ASCII letters.
    text = unicodedata.normalize("NFD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[A-Za-z0-9]+", text)
    slug = "-".join(w.lower() for w in words)
    return slug
