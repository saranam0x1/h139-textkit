import re


def slugify(text: str) -> str:
    """Lower-case, hyphen-separated slug of *text*."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    slug = "-".join(w.lower() for w in words)
    # Capitalise nothing, but make sure the slug starts with a letter or digit.
    return slug[0] + slug[1:]
