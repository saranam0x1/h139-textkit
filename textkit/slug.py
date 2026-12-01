import re


def slugify(text: str) -> str:
    """Lower-case, hyphen-separated slug of *text*."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    slug = "-".join(w.lower() for w in words)
    return slug
