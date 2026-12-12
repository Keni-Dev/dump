#!/usr/bin/env python3
"""Tiny test for check_icons.py.

Builds a good set and a bad set of icon files in a temporary folder,
runs the checker on each, and confirms the good set passes and the bad set fails.

Run:
    python3 test_check_icons.py
"""

import json
import os
import struct
import subprocess
import sys
import tempfile
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, "check_icons.py")


def png(width, height, color_type=6, srgb=False):
    """Return the bytes of a small valid PNG of one flat color."""
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    channels = {2: 3, 6: 4}[color_type]
    row = b"\x00" + bytes([21, 97, 101, 255][:channels]) * width
    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0))
    if srgb:
        out += chunk(b"sRGB", b"\x00")
    out += chunk(b"IDAT", zlib.compress(row * height, 9))
    out += chunk(b"IEND", b"")
    return out


def ico(size):
    """Return the bytes of an ICO file that holds one PNG image of the given size."""
    image = png(size, size)
    header = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(image), 22)
    return header + entry + image


def write(folder, name, data):
    path = os.path.join(folder, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    mode = "wb" if isinstance(data, bytes) else "w"
    with open(path, mode) as f:
        f.write(data)


def build_good(folder):
    write(folder, "logo/mark.svg",
          '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M10 10h80v80H10z"/></svg>')
    write(folder, "play/play-icon-512.png", png(512, 512, srgb=True))
    write(folder, "android/adaptive-foreground.png", png(1024, 1024))
    write(folder, "android/adaptive-monochrome.png", png(1024, 1024))
    write(folder, "web/apple-touch-icon.png", png(180, 180, color_type=2))
    write(folder, "web/icon-192.png", png(192, 192))
    write(folder, "web/icon-512.png", png(512, 512))
    write(folder, "web/icon-maskable-512.png", png(512, 512))
    write(folder, "web/favicon.ico", ico(32))
    write(folder, "web/manifest.webmanifest", json.dumps({"icons": [
        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ]}))
    write(folder, "web/head.html",
          '<link rel="icon" href="/favicon.ico" sizes="32x32">\n'
          '<link rel="icon" href="/icon.svg" type="image/svg+xml">\n')
    os.makedirs(os.path.join(folder, "apple", "AppIcon.icon"))
    # Files under source/ are working files and must be skipped.
    write(folder, "source/raw-trace.svg", '<svg><image href="x.png"/></svg>')


def build_bad(folder):
    write(folder, "logo/mark.svg",
          '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100">'
          '<image href="data:image/png;base64,AAAA"/><text x="0" y="10">Sprout</text></svg>')
    write(folder, "play/play-icon-512.png", png(500, 500, color_type=2))
    write(folder, "web/apple-touch-icon.png", png(120, 120))
    write(folder, "web/favicon.ico", ico(16))
    write(folder, "web/manifest.webmanifest", json.dumps({"icons": [
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
    ]}))
    write(folder, "web/head.html", '<link rel="icon" href="/favicon.ico">\n')


def run(*args):
    done = subprocess.run([sys.executable, CHECKER] + list(args), capture_output=True, text=True)
    return done.returncode, done.stdout


def expect(condition, label, failures):
    print(("ok    " if condition else "WRONG ") + label)
    if not condition:
        failures.append(label)


def main():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        good, bad = os.path.join(tmp, "good"), os.path.join(tmp, "bad")
        build_good(good)
        build_bad(bad)

        code, out = run(good)
        expect(code == 0, "good set: exit code 0", failures)
        expect("FAIL" not in out.replace("FAILED", ""), "good set: no FAIL line", failures)
        expect("raw-trace.svg" not in out, "good set: source/ folder is skipped", failures)
        expect("AppIcon.icon" in out and "NOT TESTED" in out, "good set: .icon reported as not tested", failures)
        expect("16, 24, 32 and 60 px" in out, "good set: by-hand checks listed as not tested", failures)

        code, out = run(bad)
        expect(code == 1, "bad set: exit code 1", failures)
        for needle, label in [
            ("no viewBox", "SVG without viewBox fails"),
            ("contains an <image>", "SVG with <image> fails"),
            ("contains <text>", "SVG with <text> fails"),
            ("is 500 x 500 px, must be 512 x 512", "wrong Play size fails"),
            ("must be a 32-bit PNG", "Play picture without alpha channel fails"),
            ("is 120 x 120 px, must be 180 x 180", "wrong touch icon size fails"),
            ("no 32x32 image inside", "ICO without 32x32 fails"),
            ("no 192x192 icon", "manifest without 192 fails"),
            ("no separate icon with", "manifest without separate maskable fails"),
            ("mixes maskable", "manifest with 'any maskable' fails"),
            ('no sizes="32x32"', "ICO link without sizes fails"),
            ("no link to an SVG icon", "head without SVG link fails"),
        ]:
            expect(needle in out, "bad set: " + label, failures)

        code, out = run(os.path.join(tmp, "missing"))
        expect(code == 1 and "path does not exist" in out, "missing path fails", failures)

    code, out = run("--contrast", "#156165", "#FBFAF7")
    # The real value is 6.867. The checker cuts instead of rounding, so it shows 6.86.
    expect(code == 0 and "6.86 to 1" in out, "contrast: brand on background shows 6.86 to 1", failures)
    code, out = run("--contrast", "#9A9A9A", "#FFFFFF")
    expect("2.81 to 1" in out and "Below" in out, "contrast: #9A9A9A on white is below target", failures)
    code, out = run("--contrast", "nothex", "#FFFFFF")
    expect(code == 2, "contrast: bad hex is refused", failures)

    print("")
    if failures:
        print("%d test(s) wrong" % len(failures))
        return 1
    print("all tests ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
