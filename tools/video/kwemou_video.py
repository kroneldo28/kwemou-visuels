#!/usr/bin/env python3
"""Vidéos verticales Kwemou (TikTok, Reels, Shorts) — playbook créateurs, phase 1.

Charte reprise des visuels Kwemou de novembre 2026 :
fond vert olive (61,71,43), motif de petits losanges, titres serif crème (245,234,216),
accents pêche (246,160,107), logo « kwemou » en bas.

Usage :
    from kwemou_video import video
    video(hook="...", slides=["...", "..."], out="x.mp4", track="...m4a")

Dans les textes, **mot** passe en pêche.
"""
import os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_SERIF = os.path.join(HERE, "fonts", "Fraunces.ttf")
FONT_SANS = "/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf"
LOGO = os.path.join(HERE, "assets", "logo-kwemou.png")

OLIVE = (61, 71, 43)
OLIVE_2 = (70, 81, 51)
CREAM = (245, 234, 216)
PEACH = (246, 160, 107)
W, H = 1080, 1920
FPS = 30
MARGIN = 110


def _font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try:
            f.set_variation_by_axes([wght] if "DMSans" in path else [100, 0, 144, wght])
        except Exception:
            try:
                f.set_variation_by_name("Bold")
            except Exception:
                pass
    return f


def serif(size):
    f = ImageFont.truetype(FONT_SERIF, size)
    try:
        axes = f.get_variation_axes()
        vals = []
        for a in axes:
            n = a.get("name", b"")
            n = n.decode() if isinstance(n, bytes) else n
            if "eight" in n:
                vals.append(800)
            elif "ptical" in n:
                vals.append(min(144, a["maximum"]))
            elif "oft" in n:
                vals.append(50)
            else:
                vals.append(a["default"])
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def sans(size, bold=False):
    f = ImageFont.truetype(FONT_SANS, size)
    try:
        axes = f.get_variation_axes()
        vals = []
        for a in axes:
            n = a.get("name", b"")
            n = n.decode() if isinstance(n, bytes) else n
            vals.append((700 if bold else 500) if "eight" in n else a["default"])
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def background():
    im = Image.new("RGB", (W, H), OLIVE)
    d = ImageDraw.Draw(im)
    step = 90
    for y in range(step // 2, H, step):
        for x in range(step // 2, W, step):
            r = 7
            for dx, dy in ((0, -r), (r, 0), (0, r), (-r, 0)):
                cx, cy = x + dx, y + dy
                d.polygon([(cx, cy - 4), (cx + 4, cy), (cx, cy + 4), (cx - 4, cy)], fill=OLIVE_2)
    return im


def fr(s):
    s = s.replace("'", "’")
    s = re.sub(r"\s*([;:!?»])", " \\1", s)
    s = re.sub(r"«\s*", "« ", s)
    return s


def _wrap(draw, text, font, max_w):
    """Coupe en lignes ; renvoie [(mots[(txt, accent)])]."""
    toks = []
    for part in re.split(r"(\*\*.+?\*\*)", text):
        acc = part.startswith("**")
        part = part.strip("*")
        for w in part.split():
            if toks and re.match(r"^[,.;:!?»)…]", w):
                sep = " " if w[0] in ";:!?»" else ""
                toks[-1] = (toks[-1][0] + sep + w, toks[-1][1])
            else:
                toks.append((w, acc))
    lines, cur = [], []
    for t in toks:
        trial = " ".join(w for w, _ in cur + [t])
        if cur and draw.textlength(trial, font=font) > max_w:
            lines.append(cur)
            cur = [t]
        else:
            cur.append(t)
    if cur:
        lines.append(cur)
    return lines


def frame(text, out, kind="body", tag=None):
    """kind: hook (gros serif), body (serif moyen), cta (lien)."""
    im = background()
    d = ImageDraw.Draw(im)
    text = fr(text)
    max_w = W - 2 * MARGIN
    size = {"hook": 96, "body": 76, "cta": 70}[kind]
    font = serif(size)
    lines = _wrap(d, text, font, max_w)
    while len(lines) > (7 if kind == "hook" else 8) and size > 50:
        size -= 6
        font = serif(size)
        lines = _wrap(d, text, font, max_w)
    lh = int(size * 1.22)
    total = lh * len(lines)
    y = (H - total) // 2 - 60
    if tag:
        tf = sans(34, bold=True)
        tw = d.textlength(tag.upper(), font=tf)
        d.rounded_rectangle((MARGIN, y - 120, MARGIN + tw + 56, y - 56), radius=32, fill=PEACH)
        d.text((MARGIN + 28, y - 112), tag.upper(), font=tf, fill=OLIVE)
    for line in lines:
        x = MARGIN
        for i, (w, acc) in enumerate(line):
            word = w + (" " if i < len(line) - 1 else "")
            d.text((x, y), word, font=font, fill=PEACH if acc else CREAM)
            x += d.textlength(word, font=font)
        y += lh
    if os.path.exists(LOGO):
        lg = Image.open(LOGO).convert("RGBA")
        lw = 300
        lg = lg.resize((lw, int(lg.size[1] * lw / lg.size[0])), Image.LANCZOS)
        im.paste(lg, ((W - lw) // 2, H - 260), lg)
    im.save(out)
    return out


def duration(text):
    n = len(re.sub(r"\*", "", text).split())
    return max(2.6, min(8.0, 1.6 + 0.32 * n))


def render(frames, durs, out, track=None, xfade=0.3):
    tmp = tempfile.mkdtemp()
    segs = []
    for i, (f, dsec) in enumerate(zip(frames, durs)):
        s = os.path.join(tmp, f"s{i}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", f, "-t", f"{dsec:.2f}",
                        "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", s], check=True)
        segs.append(s)
    # enchaînement avec fondus
    inputs, filt, last, off = [], [], "0:v", 0.0
    for s in segs:
        inputs += ["-i", s]
    for i in range(1, len(segs)):
        off += durs[i - 1] - xfade
        lab = f"v{i}"
        filt.append(f"[{last}][{i}:v]xfade=transition=fade:duration={xfade}:offset={off:.2f}[{lab}]")
        last = lab
    total = sum(durs) - xfade * (len(durs) - 1)
    silent = os.path.join(tmp, "v.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs
    if filt:
        cmd += ["-filter_complex", ";".join(filt), "-map", f"[{last}]"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), silent]
    subprocess.run(cmd, check=True)
    if track:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", track, "-t", f"{total:.2f}",
                        "-af", f"afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5,volume=0.6",
                        "-c:v", "copy", "-c:a", "aac", "-shortest", out], check=True)
    else:
        os.replace(silent, out)
    return out


def video(hook, slides, out, cta="kwemou.com/rejoindre", tag=None, track=None):
    tmp = tempfile.mkdtemp()
    frames, durs = [], []
    frames.append(frame(hook, os.path.join(tmp, "f0.png"), "hook", tag=tag))
    durs.append(duration(hook) + 0.6)
    for i, s in enumerate(slides, 1):
        frames.append(frame(s, os.path.join(tmp, f"f{i}.png"), "body"))
        durs.append(duration(s))
    frames.append(frame(f"**{cta}**", os.path.join(tmp, "fz.png"), "cta"))
    durs.append(3.0)
    return render(frames, durs, out, track=track), frames
