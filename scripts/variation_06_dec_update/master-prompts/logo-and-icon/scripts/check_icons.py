#!/usr/bin/env python3
"""Check exported logo and icon files.

Usage:
    python3 check_icons.py <folder or file> [more folders or files]
    python3 check_icons.py --contrast "#156165" "#FBFAF7"

Standard library only. It checks what can be read from the files themselves
and prints NOT TESTED for everything it cannot check. It never guesses.

Exit code: 0 when nothing failed, 1 when at least one check failed,
2 when it was called wrongly.
"""

import json
import os
import re
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# file name -> (rule, size). "exact" means width and height must equal size.
# "min" means a square at least that large.
KNOWN_PNG = {
    "play-icon-512.png": ("exact", 512),
    "apple-touch-icon.png": ("exact", 180),
    "icon-192.png": ("exact", 192),
    "icon-512.png": ("exact", 512),
    "icon-maskable-512.png": ("exact", 512),
    "adaptive-foreground.png": ("min", 512),
    "adaptive-monochrome.png": ("min", 512),
    "adaptive-background.png": ("min", 512),
}
PLAY_MAX_BYTES = 1024 * 1024

# Checks only a person, a device or a browser can do.
MANUAL_CHECKS = [
    "the mark at 16, 24, 32 and 60 px: shrink it and look",
    "cliché motifs, baked corners, shadows and highlights: look at each layer",
    "safe zones (Android 66 of 108 dp, web maskable circle, Apple template grid): measure or view under masks",
    "the six Apple looks: open the .icon file in Icon Composer and view each one",
    "icons on an iPhone simulator, an Android emulator and in a browser tab",
]

results = []  # (status, path, message)


def add(status, path, message):
    results.append((status, path, message))


def read_png(path):
    """Return a dict with width, height, bit depth, color type and chunk names."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIGNATURE or data[12:16] != b"IHDR":
        return None
    width, height, depth, color_type = struct.unpack(">IIBB", data[16:26])
    chunks = []
    pos = 8
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunks.append(data[pos + 4:pos + 8].decode("latin-1"))
        pos += 12 + length
    return {"width": width, "height": height, "depth": depth,
            "color_type": color_type, "chunks": chunks, "bytes": len(data)}


def check_png(path):
    name = os.path.basename(path).lower()
    info = read_png(path)
    if info is None:
        add("FAIL", path, "not a PNG file (wrong file header)")
        return
    w, h = info["width"], info["height"]
    rule = KNOWN_PNG.get(name)
    if rule is None:
        add("NOT TESTED", path,
            "%d x %d px; no expected size for this file name" % (w, h))
        return
    kind, size = rule
    if kind == "exact":
        if (w, h) == (size, size):
            add("PASS", path, "%d x %d px" % (w, h))
        else:
            add("FAIL", path, "is %d x %d px, must be %d x %d" % (w, h, size, size))
    else:
        if w == h and w >= size:
            add("PASS", path, "square, %d px (at least %d)" % (w, size))
        else:
            add("FAIL", path, "is %d x %d px, must be square and at least %d" % (w, h, size))

    if name == "play-icon-512.png":
        if info["depth"] == 8 and info["color_type"] == 6:
            add("PASS", path, "32-bit PNG (8 bits per channel, with alpha channel)")
        else:
            add("FAIL", path,
                "must be a 32-bit PNG (8-bit RGBA); found bit depth %d, color type %d"
                % (info["depth"], info["color_type"]))
        if info["bytes"] <= PLAY_MAX_BYTES:
            add("PASS", path, "%d KB (limit 1024 KB)" % (info["bytes"] // 1024))
        else:
            add("FAIL", path, "%d KB is over the 1024 KB limit" % (info["bytes"] // 1024))
        if "sRGB" in info["chunks"]:
            add("PASS", path, "file is marked sRGB")
        elif "iCCP" in info["chunks"]:
            add("NOT TESTED", path, "has an embedded color profile; confirm it is sRGB")
        else:
            add("NOT TESTED", path, "no color space marked in the file; confirm it is sRGB")
        add("NOT TESTED", path, "full square, no rounded corners, no outer shadow: look at it")
    if name == "apple-touch-icon.png" and info["color_type"] in (4, 6):
        add("NOT TESTED", path, "has an alpha channel; confirm the picture is fully opaque")


def check_svg(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    root = re.search(r"<svg\b[^>]*>", text, flags=re.S | re.I)
    if not root:
        add("FAIL", path, "no <svg> element found")
        return
    if re.search(r"\bviewBox\s*=", root.group(0)):
        add("PASS", path, "has a viewBox")
    else:
        add("FAIL", path, "no viewBox on the <svg> element")
    if re.search(r"<image\b", text, flags=re.I) or "data:image" in text:
        add("FAIL", path, "contains an <image> or an embedded picture; it is not a real vector")
    else:
        add("PASS", path, "no <image> and no embedded picture")
    if re.search(r"<text\b", text, flags=re.I):
        add("FAIL", path, "contains <text>; convert text to outlines")
    else:
        add("PASS", path, "no <text>")
    add("NOT TESTED", path, "SVGO version 4 or later was run: check with `npx svgo --version`")


def check_ico(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 6:
        add("FAIL", path, "not an ICO file (too short)")
        return
    reserved, kind, count = struct.unpack("<HHH", data[:6])
    if reserved != 0 or kind != 1 or count == 0 or len(data) < 6 + 16 * count:
        add("FAIL", path, "not an ICO file (wrong file header)")
        return
    sizes = []
    for i in range(count):
        w, h = data[6 + 16 * i], data[7 + 16 * i]
        sizes.append((w or 256, h or 256))
    listed = ", ".join("%dx%d" % s for s in sizes)
    if (32, 32) in sizes:
        add("PASS", path, "holds a 32x32 image (sizes: %s)" % listed)
    else:
        add("FAIL", path, "no 32x32 image inside (sizes: %s)" % listed)


def check_manifest(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (ValueError, OSError) as err:
        add("FAIL", path, "cannot be read as JSON: %s" % err)
        return
    icons = data.get("icons") if isinstance(data, dict) else None
    if not isinstance(icons, list):
        add("FAIL", path, "no icons list")
        return
    plain = set()
    maskable_alone = False
    combined = False
    for icon in icons:
        purposes = str(icon.get("purpose", "any")).split()
        sizes = str(icon.get("sizes", "")).split()
        if "maskable" in purposes and len(purposes) > 1:
            combined = True
        if purposes == ["maskable"]:
            maskable_alone = True
        if "any" in purposes and "maskable" not in purposes:
            plain.update(sizes)
    for size in ("192x192", "512x512"):
        if size in plain:
            add("PASS", path, "lists a %s icon" % size)
        else:
            add("FAIL", path, "no %s icon with the normal purpose" % size)
    if maskable_alone:
        add("PASS", path, "lists a separate maskable icon")
    else:
        add("FAIL", path, "no separate icon with \"purpose\": \"maskable\"")
    if combined:
        add("FAIL", path, "one icon mixes maskable with another purpose; use a separate file")


def check_html(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    links = re.findall(r"<link\b[^>]*>", text, flags=re.I | re.S)
    ico = [l for l in links if re.search(r"href\s*=\s*[\"'][^\"']*\.ico[\"']", l, flags=re.I)]
    if not ico:
        add("NOT TESTED", path, "no link to a .ico file in this page")
        return
    if any(re.search(r"sizes\s*=\s*[\"']32x32[\"']", l, flags=re.I) for l in ico):
        add("PASS", path, "the .ico link has sizes=\"32x32\"")
    else:
        add("FAIL", path, "the .ico link has no sizes=\"32x32\"")
    if any(re.search(r"\.svg[\"']", l, flags=re.I) for l in links):
        add("PASS", path, "links an SVG icon")
    else:
        add("FAIL", path, "no link to an SVG icon")


def check_path(path):
    lower = path.lower()
    if lower.endswith(".png"):
        check_png(path)
    elif lower.endswith(".svg"):
        check_svg(path)
    elif lower.endswith(".ico"):
        check_ico(path)
    elif lower.endswith(".webmanifest") or os.path.basename(lower) == "manifest.json":
        check_manifest(path)
    elif lower.endswith((".html", ".htm")):
        check_html(path)


def walk(target):
    if os.path.isfile(target):
        check_path(target)
        return
    for folder, subfolders, files in os.walk(target):
        subfolders.sort()
        for sub in list(subfolders):
            if sub.lower().endswith(".icon"):
                add("NOT TESTED", os.path.join(folder, sub),
                    "Icon Composer file: open it in Icon Composer; check 4 groups or fewer and view the six looks")
                subfolders.remove(sub)
            elif sub in ("source", "node_modules", ".git"):
                subfolders.remove(sub)
        for name in sorted(files):
            if name.lower().endswith(".icon"):
                add("NOT TESTED", os.path.join(folder, name),
                    "Icon Composer file: open it in Icon Composer; check 4 groups or fewer and view the six looks")
            else:
                check_path(os.path.join(folder, name))


def luminance(hex_color):
    value = hex_color.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        raise ValueError("not a hex color: %s" % hex_color)
    channels = []
    for i in (0, 2, 4):
        c = int(value[i:i + 2], 16) / 255.0
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(first, second):
    a, b = luminance(first), luminance(second)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def main(argv):
    if len(argv) == 4 and argv[1] == "--contrast":
        try:
            ratio = contrast(argv[2], argv[3])
        except ValueError as err:
            print(err)
            return 2
        # Cut, do not round: 2.999 must not show as 3.00.
        shown = int(ratio * 100) / 100.0
        print("Contrast %s on %s: %.2f to 1" % (argv[2], argv[3], shown))
        if ratio >= 3:
            print("Meets the 3 to 1 design target.")
        else:
            print("Below the 3 to 1 design target.")
        print("For a logo, 3 to 1 is a design target, not a WCAG rule: WCAG exempts logos.")
        return 0
    if len(argv) < 2 or argv[1].startswith("-"):
        print(__doc__)
        return 2
    for target in argv[1:]:
        if not os.path.exists(target):
            add("FAIL", target, "path does not exist")
            continue
        walk(target)
    for item in MANUAL_CHECKS:
        add("NOT TESTED", "(by hand)", item)
    for status, path, message in results:
        print("%-10s %s: %s" % (status, path, message))
    counts = {s: sum(1 for r in results if r[0] == s) for s in ("PASS", "FAIL", "NOT TESTED")}
    print("")
    print("%d passed, %d failed, %d not tested" % (counts["PASS"], counts["FAIL"], counts["NOT TESTED"]))
    if counts["FAIL"]:
        print("Result: FAILED")
        return 1
    print("Result: nothing failed. Lines marked NOT TESTED still need a person.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
