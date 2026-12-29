#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""사이트에 쓰인 글자만 남겨 Pretendard woff2 를 서브셋한다 (SIL OFL 1.1)."""
import os, subprocess, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "/workspace/.tmp-fonts"
OUT = os.path.join(ROOT, "assets", "fonts")
CHARS = os.path.join(ROOT, "tools", "chars.txt")

chars = set()
for pat in ("**/*.html", "**/*.js", "data/*.json", "llms.txt"):
    for fp in glob.glob(os.path.join(ROOT, pat), recursive=True):
        with open(fp, encoding="utf-8") as f:
            chars.update(f.read())
chars.update("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~·…—–‘’“”×→←↑↓")
chars = "".join(sorted(c for c in chars if ord(c) >= 32))
os.makedirs(OUT, exist_ok=True)
with open(CHARS, "w", encoding="utf-8") as f:
    f.write(chars)
print("unique chars:", len(chars))

for weight in ("Regular", "SemiBold", "Bold"):
    src = os.path.join(SRC, f"Pretendard-{weight}.woff2")
    dst = os.path.join(OUT, f"Pretendard-{weight}.woff2")
    subprocess.run(["pyftsubset", src, f"--text-file={CHARS}", "--flavor=woff2",
                    f"--output-file={dst}", "--layout-features=*", "--no-hinting",
                    "--desubroutinize"], check=True)
    print(weight, os.path.getsize(dst), "bytes")
