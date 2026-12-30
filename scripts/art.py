"""
Shared drawing helpers of the profile pictures: words as outlines (GitHub serves pictures without web fonts), photographs
embedded as JPEG or WebP (a picture in a README cannot fetch anything), and the frame every picture sits in.
"""
import base64
import io
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "profile" / "art"
PICTURES = ROOT / "scripts" / "pictures"
FACES = {}
CACHE = {}


def face(name, *files, **axes):
    """Registers a face: the font files searched in order, and fixed axes such as wdth."""
    FACES[name] = (files, axes)


def font(name, weight, char):
    files, axes = FACES[name]
    for file in files:
        key = (name, weight, file)
        if key not in CACHE:
            loaded = TTFont(str(file).format(weight=weight))
            if "fvar" in loaded:
                loaded = instantiateVariableFont(loaded, {"wght": weight, **axes})
            CACHE[key] = (loaded, loaded.getGlyphSet(), loaded.getBestCmap())
        if ord(char) in CACHE[key][2]:
            return CACHE[key]
    raise SystemExit(f"no glyph for {char!r} in {name}")


def width(words, size, name, weight, track=0.0):
    total = 0
    for char in words:
        f, _, cmap = font(name, weight, char)
        total += f["hmtx"][cmap[ord(char)]][0] * size / f["head"].unitsPerEm + track * size
    return total - track * size


def text(x, y, words, size, fill, name, weight, anchor="start", track=0.0, extra=""):
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(words, size, name, weight, track)
    done = []
    for char in words:
        f, glyphs, cmap = font(name, weight, char)
        scale = size / f["head"].unitsPerEm
        pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        glyphs[cmap[ord(char)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        done.append(pen.getCommands())
        x += f["hmtx"][cmap[ord(char)]][0] * scale + track * size
    return f'<path fill="{fill}" {extra}d="{"".join(done)}"/>'


def photo(file, x, y, w, h, centre=(0.5, 0.5), scale=1.6, quality=80, extra=""):
    """A photograph cut to the box and embedded; one with transparency stays WebP."""
    image = Image.open(PICTURES / file)
    clear = image.mode in ("RGBA", "LA")
    image = ImageOps.exif_transpose(image).convert("RGBA" if clear else "RGB")
    image = ImageOps.fit(image, (round(w * scale), round(h * scale)), Image.LANCZOS, centering=centre)
    data = io.BytesIO()
    image.save(data, "WEBP" if clear else "JPEG", quality=quality, **({} if clear else {"optimize": True, "progressive": True}))
    kind = "webp" if clear else "jpeg"
    return f'<image href="data:image/{kind};base64,{base64.b64encode(data.getvalue()).decode()}" x="{x}" y="{y}" width="{w}" height="{h}" {extra}/>'


def drawing(path, x, y, height, box=None):
    """An SVG logo placed in the picture at the given height."""
    source = Path(path).read_text().strip()
    left, top, w, h = box or [float(n) for n in re.search(r'viewBox="([^"]+)"', source)[1].split()]
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$|<title>.*?</title>", "", source, flags=re.S)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{height * w / h:.1f}" height="{height}" viewBox="{left} {top} {w} {h}">{inner}</svg>'


def frame(name, w, h, label, body, defs="", css="", radius=20):
    OUT.mkdir(parents=True, exist_ok=True)
    motion = f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if css else ""
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
        f'<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>{defs}</defs>{motion}'
        f'<g clip-path="url(#frame)">{body}</g></svg>\n')


def sizes():
    print("\n".join(f"{p.name} {p.stat().st_size // 1024} KB" for p in sorted(OUT.glob("*.svg"))))
