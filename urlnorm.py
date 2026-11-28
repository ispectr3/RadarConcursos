"""Normalização de URL para deduplicação estável."""

from __future__ import annotations

from urllib.parse import unquote_plus, urldefrag, urlparse, urlunparse


TRACKING_QUERY_KEYS = {"fbclid", "gclid", "msclkid"}


def normalize_url(url: str) -> str:
    raw = url.strip()
    raw, _frag = urldefrag(raw)
    p = urlparse(raw)
    if not p.scheme or not p.netloc:
        return raw
    path = p.path or "/"
    if len(path) > 1:
        path = path.rstrip("/")
    netloc = p.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    scheme = p.scheme.lower()
    if scheme == "http":
        scheme = "https"
    query_parts = []
    for part in p.query.split("&"):
        key = unquote_plus(part.partition("=")[0]).lower()
        if key.startswith("utm_") or key in TRACKING_QUERY_KEYS:
            continue
        query_parts.append(part)
    return urlunparse((scheme, netloc, path, "", "&".join(query_parts), ""))
