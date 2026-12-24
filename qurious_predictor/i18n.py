"""UI language detection, locale registry and translated messages.

Every language is a module in ``qurious_predictor.locales`` that sets ``CODE``
(language tag), ``NAME`` (the language's own name) and ``MESSAGES`` (a dict
from the English source text to the translation). English needs no module:
the message key is the English text. Adding a language means adding one
module there; the app detects the system language and lists every registered
language in the interface.
"""

from __future__ import annotations

import importlib
import locale as _locale
import os
import pkgutil
import sys

FALLBACK = "en"


def _discover() -> dict[str, dict]:
    catalogs: dict[str, dict] = {FALLBACK: {"name": "English", "messages": {}}}
    from . import locales

    for info in pkgutil.iter_modules(locales.__path__):
        if info.name.startswith("_"):
            continue
        module = importlib.import_module(f"{locales.__name__}.{info.name}")
        code = getattr(module, "CODE", "")
        if code and code != FALLBACK:
            catalogs[code] = {"name": getattr(module, "NAME", code), "messages": dict(getattr(module, "MESSAGES", {}))}
    return catalogs


CATALOGS = _discover()


def _windows_ui_language() -> str:
    """First preferred Windows display language, as a locale name (for example ``zh-CN``)."""
    try:
        import ctypes
        from ctypes import wintypes

        MUI_LANGUAGE_NAME = 0x8
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        get = kernel32.GetUserPreferredUILanguages
        get.argtypes = [wintypes.ULONG, ctypes.POINTER(wintypes.ULONG), ctypes.c_wchar_p, ctypes.POINTER(wintypes.ULONG)]
        get.restype = wintypes.BOOL
        count, size = wintypes.ULONG(0), wintypes.ULONG(0)
        if not get(MUI_LANGUAGE_NAME, ctypes.byref(count), None, ctypes.byref(size)) or not size.value:
            return ""
        buf = (ctypes.c_wchar * size.value)()
        if not get(MUI_LANGUAGE_NAME, ctypes.byref(count), buf, ctypes.byref(size)):
            return ""
        names = [x for x in "".join(buf).split("\x00") if x]
        return names[0] if names else ""
    except Exception:
        return ""


def system_language() -> str:
    """The system language, normalized to a supported locale tag (empty when none matches)."""
    name = ""
    if sys.platform == "win32":
        name = _windows_ui_language()
    if not name:
        try:
            name = _locale.getlocale()[0] or ""
        except Exception:
            name = ""
    if not name:
        name = os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or ""
    if not name:
        name = os.environ.get("LANGUAGE", "").split(":")[0]
    return normalize(name)


def normalize(code: str | None) -> str:
    """Map a locale name (``zh_CN``, ``en-US``, ``pt-BR``) to a registered language, or ``""``."""
    raw = (code or "").strip().replace("_", "-").lower()
    if not raw or raw in ("c", "posix", "auto"):
        return ""
    if raw in CATALOGS:
        return raw
    base = raw.split("-")[0]
    for supported in sorted(CATALOGS):          # a region variant falls back to the same language
        if supported.split("-")[0] == base:
            return supported
    return ""


def resolve(preference: str | None) -> str:
    """The interface language: ``auto`` (or empty) follows the system, else the stored choice."""
    pref = (preference or "auto").strip()
    if pref.lower() in ("auto", ""):
        return system_language() or FALLBACK
    return normalize(pref) or FALLBACK


def languages() -> list[dict]:
    return [{"code": code, "name": entry["name"]} for code, entry in CATALOGS.items()]


def messages(code: str | None) -> dict:
    return dict(CATALOGS.get(normalize(code) or FALLBACK, {}).get("messages", {}))


def translate(code: str | None, key: str, **values) -> str:
    """Translate ``key`` (the English source text) with ``{name}`` placeholders filled in."""
    text = CATALOGS.get(normalize(code) or FALLBACK, {}).get("messages", {}).get(key, key)
    for name, value in values.items():
        text = text.replace("{" + name + "}", str(value))
    return text
