#!/usr/bin/env python3
"""Check a brand-tokens.json file. Standard library only.

Usage: python3 check_tokens.py path/to/brand-tokens.json

It fails (exit code 1) when:
- a color has no hex value, is outside sRGB, or its hex does not match its components;
- a listed color pair is below its WCAG 2.2 AA minimum, or the recorded ratio
  does not match the ratio computed here;
- text on background is not listed for both light and dark;
- a font has no complete licence record.

A font marked "pending licence" passes with a warning: it may be named in the
file, but its font files must stay out of the project.
"""
import json
import math
import sys

EXT = "brand-tokens"
MINIMUM = {"text": 4.5, "large-text": 3.0, "ui": 3.0}
SURFACES = ("app", "website", "logo")
SURFACE_VALUES = ("allowed", "allowed-with-conditions", "not-allowed", "not-confirmed")
STATUSES = ("cleared", "pending licence", "system font")
GENERIC = {
    "serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui",
    "ui-serif", "ui-sans-serif", "ui-monospace", "ui-rounded", "-apple-system",
}


def encode(c):
    """Linear light to an sRGB channel."""
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def decode(c):
    """sRGB channel to linear light (WCAG 2 formula)."""
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def oklch_to_srgb(l, c, h):
    a = c * math.cos(math.radians(h))
    b = c * math.sin(math.radians(h))
    l_ = (l + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (l - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (l - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (
        4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
        -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
        -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_,
    )


def hex_to_srgb(text):
    text = text.lstrip("#")
    return tuple(int(text[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(rgb):
    r, g, b = (decode(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(hex_a, hex_b):
    a, b = luminance(hex_to_srgb(hex_a)), luminance(hex_to_srgb(hex_b))
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def find(tokens, path):
    node = tokens
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def walk(node, path=""):
    """Yield (path, token) for every token under node."""
    if not isinstance(node, dict):
        return
    if "$value" in node:
        yield path, node
        return
    for key, child in node.items():
        if not key.startswith("$"):
            yield from walk(child, f"{path}.{key}" if path else key)


def check_colors(tokens, errors):
    hexes = {}
    for path, token in walk(tokens.get("color", {}), "color"):
        value = token["$value"]
        if not isinstance(value, dict) or "components" not in value:
            errors.append(f"{path}: color must be an object with colorSpace and components")
            continue
        hex_value = value.get("hex")
        if not (isinstance(hex_value, str) and len(hex_value) == 7 and hex_value[0] == "#"):
            errors.append(f"{path}: add a 6-digit hex value beside the components")
            continue
        space, comps = value.get("colorSpace"), value["components"]
        if space == "oklch":
            linear = oklch_to_srgb(*comps)
            if min(linear) < -0.002 or max(linear) > 1.002:
                errors.append(f"{path}: outside sRGB; lower the chroma")
                continue
            rgb = tuple(encode(min(max(c, 0), 1)) for c in linear)
        elif space == "srgb":
            rgb = tuple(comps)
        else:
            errors.append(f"{path}: colorSpace must be oklch or srgb for this check")
            continue
        if any(abs(a - b) * 255 > 2 for a, b in zip(rgb, hex_to_srgb(hex_value))):
            got = "#" + "".join(f"{round(c * 255):02X}" for c in rgb)
            errors.append(f"{path}: hex {hex_value} does not match components ({got})")
            continue
        if value.get("alpha", 1) != 1:
            errors.append(f"{path}: see-through color; contrast needs a solid color")
            continue
        hexes[path] = hex_value
    return hexes


def check_contrast(ext, hexes, errors):
    rows = ext.get("contrast") or []
    if not rows:
        errors.append("contrast: no color pairs listed")
    seen = set()
    for row in rows:
        fg, bg, use = row.get("foreground"), row.get("background"), row.get("use")
        name = f"{fg} on {bg}"
        if fg not in hexes or bg not in hexes:
            errors.append(f"contrast: {name}: color not found or not valid")
            continue
        if use not in MINIMUM:
            errors.append(f"contrast: {name}: use must be one of {sorted(MINIMUM)}")
            continue
        ratio = contrast(hexes[fg], hexes[bg])
        seen.add((fg, bg))
        verdict = "pass" if ratio >= MINIMUM[use] else "FAIL"
        print(f"  {verdict}  {ratio:5.2f}:1  (needs {MINIMUM[use]}:1, {use})  {name}")
        if ratio < MINIMUM[use]:
            errors.append(f"contrast: {name} is {ratio:.2f}:1, needs {MINIMUM[use]}:1")
        recorded = row.get("ratio")
        if not isinstance(recorded, (int, float)) or abs(recorded - ratio) > 0.05:
            errors.append(f"contrast: {name}: recorded ratio {recorded} should be {ratio:.2f}")
    for mode in ("light", "dark"):
        if (f"color.{mode}.text", f"color.{mode}.background") not in seen:
            errors.append(f"contrast: list color.{mode}.text on color.{mode}.background")


def check_fonts(tokens, ext, errors, warnings):
    records = ext.get("fonts") or {}
    used = set()
    for path, token in walk(tokens.get("font", {}), "font"):
        if token.get("$type", tokens["font"].get("$type")) != "fontFamily":
            continue
        value = token["$value"]
        first = value if isinstance(value, str) else value[0]
        if first.lower() not in GENERIC:
            used.add(first)
    if not used:
        warnings.append("fonts: only system fonts are used; no licence record needed")
    for name in sorted(used | set(records)):
        record = records.get(name)
        if not isinstance(record, dict):
            errors.append(f"fonts: {name} has no licence record")
            continue
        for key in ("licence", "source", "dateChecked"):
            if not isinstance(record.get(key), str) or not record[key].strip():
                errors.append(f"fonts: {name}: '{key}' is missing")
        if not isinstance(record.get("subsettingAllowed"), bool):
            errors.append(f"fonts: {name}: 'subsettingAllowed' must be true or false")
        surfaces = record.get("surfaces") or {}
        for surface in SURFACES:
            if surfaces.get(surface) not in SURFACE_VALUES:
                errors.append(f"fonts: {name}: surfaces.{surface} must be one of {SURFACE_VALUES}")
        status = record.get("status")
        if status not in STATUSES:
            errors.append(f"fonts: {name}: status must be one of {STATUSES}")
        if status == "pending licence":
            warnings.append(f"fonts: {name} is pending licence; keep its files out of the project")
        if "itf" in str(record.get("licence", "")).lower() and record.get("subsettingAllowed"):
            errors.append(f"fonts: {name}: the ITF Free Font License forbids subsetting")
        for surface in SURFACES:
            if surfaces.get(surface) == "not-confirmed":
                warnings.append(f"fonts: {name}: {surface} use is not confirmed; check before relying on it")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as handle:
            tokens = json.load(handle)
    except (OSError, ValueError) as problem:
        print(f"Cannot read {sys.argv[1]}: {problem}")
        return 1
    ext = (tokens.get("$extensions") or {}).get(EXT)
    if not isinstance(ext, dict):
        print(f'Missing "$extensions" > "{EXT}" block.')
        return 1
    errors, warnings = [], []
    hexes = check_colors(tokens, errors)
    print("Contrast (WCAG 2.2 AA):")
    check_contrast(ext, hexes, errors)
    check_fonts(tokens, ext, errors, warnings)
    for line in warnings:
        print(f"WARNING  {line}")
    for line in errors:
        print(f"ERROR    {line}")
    print("FAILED" if errors else "PASSED")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
