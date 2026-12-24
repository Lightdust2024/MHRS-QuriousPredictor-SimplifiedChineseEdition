"""Interface language: detection, catalogs, page coverage and translated skill values."""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

from qurious_predictor import i18n, skill_values

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "qurious_predictor" / "web" / "index.html"


def test_language_normalization_and_fallback():
    assert i18n.normalize("zh-CN") == "zh-cn"
    assert i18n.normalize("zh_Hans_CN") == "zh-cn"
    assert i18n.normalize("zh-TW") == "zh-cn"      # same language, other region
    assert i18n.normalize("en-US") == "en"
    assert i18n.normalize("pt-BR") == ""
    assert i18n.resolve("zh-cn") == "zh-cn"
    assert i18n.resolve("pt-BR") == "en"
    assert i18n.resolve("auto") in i18n.CATALOGS
    assert {"code": "en", "name": "English"} in i18n.languages()
    assert any(lang["code"] == "zh-cn" and lang["name"] == "简体中文" for lang in i18n.languages())


def _js_unescape(raw: str) -> str:
    body = raw[1:-1]
    return re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t", "r": "\r"}.get(m.group(1), m.group(1)), body)


def _tr_keys(script: str) -> set[str]:
    keys = set()
    for m in re.finditer(r"\btr\(\s*(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`)", script):
        keys.add(re.sub(r"\s+", " ", _js_unescape(m.group(1))).strip())
    return keys


class _Static(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.keys = set()

    def handle_data(self, data):
        text = data.strip()
        if text and re.search(r"[A-Za-z]{2,}", text):
            self.keys.add(re.sub(r"\s+", " ", text))

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("title", "placeholder", "aria-label") and value and re.search(r"[A-Za-z]{2,}", value):
                self.keys.add(re.sub(r"\s+", " ", value))


def test_chinese_catalog_covers_every_interface_key():
    page = PAGE.read_text(encoding="utf-8")
    script = re.findall(r"<script>(.*?)</script>", page, re.S)[-1]
    static = _Static()
    static.feed(page[page.index("<body>"):page.index("<script>")])
    messages = {re.sub(r"\s+", " ", key).strip(): value for key, value in i18n.messages("zh-cn").items()}
    # Keys chosen at run time from JavaScript data (part, element and sharpness names, way names)
    dynamic = {"Head", "Chest", "Arms", "Waist", "Legs", "Fire", "Water", "Thunder", "Ice", "Dragon",
               "Red", "Orange", "Yellow", "Green", "Blue", "White", "Purple", "Low", "High", "Master"}
    missing = sorted(key for key in _tr_keys(script) | static.keys | dynamic if key not in messages)
    assert not missing, f"missing zh-cn messages: {missing[:20]}"


def test_catalog_placeholders_survive_translation():
    for key, text in i18n.messages("zh-cn").items():
        assert text.strip(), key
        assert set(re.findall(r"\{(\w+)\}", key)) == set(re.findall(r"\{(\w+)\}", text)), key


def test_skill_values_chinese_cover_every_entry():
    for name, entry in {**skill_values.VALUES, **skill_values.UNVERIFIED_VALUES}.items():
        assert len(entry.get("zh-cn", [])) == len(entry["en"]), name
    assert "会心" in skill_values.VALUES["Bloodlust"]["zh-cn"][0]
    values = skill_values.supplement({"en": "Bloodlust"}, 3, "zh-cn")
    assert values["levels"] == skill_values.VALUES["Bloodlust"]["zh-cn"]
    assert skill_values.supplement({"en": "Bloodlust"}, 3, "pt-br")["levels"] == skill_values.VALUES["Bloodlust"]["pt"]
    assert skill_values.supplement({"en": "Bloodlust"}, 3, "fr")["levels"] == skill_values.VALUES["Bloodlust"]["en"]
