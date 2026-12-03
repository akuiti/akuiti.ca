#!/usr/bin/env python3
"""Generate OG/Twitter share images (1200x630) for akuiti.ca — EN + FR.

Aligned with the Akuiti logo: charcoal ink background, network mark with
red / orange / blue nodes."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (29, 31, 32)        # charcoal
PAPER = (247, 247, 246)
GREY = (150, 154, 152)
RED = (240, 104, 95)
ORANGE = (240, 169, 95)
BLUE = (98, 177, 216)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def network_mark(d, cx, cy, scale=1.0):
    """Draw the Akuiti network mark: hub + 6 spokes + coloured nodes."""
    hub_r = 9 * scale
    node_r = 6.5 * scale
    nodes = [  # (x, y) multipliers around centre, colour
        (-1.25, -1.25, ORANGE), (1.2, -1.1, RED), (1.9, 0.3, RED),
        (1.1, 1.45, RED), (-1.0, 1.45, BLUE), (-1.8, 0.25, ORANGE),
    ]
    for mx, my, col in nodes:
        nx, ny = cx + mx * 12 * scale, cy + my * 12 * scale
        d.line([(cx, cy), (nx, ny)], fill=GREY, width=max(2, int(2 * scale)))
    d.ellipse([cx - hub_r, cy - hub_r, cx + hub_r, cy + hub_r],
              fill=(90, 94, 92), outline=GREY, width=max(2, int(2 * scale)))
    for mx, my, col in nodes:
        nx, ny = cx + mx * 12 * scale, cy + my * 12 * scale
        d.ellipse([nx - node_r, ny - node_r, nx + node_r, ny + node_r], fill=col)


def make(path, tagline, mono_label):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # faint grid
    for x in range(0, W, 48):
        d.line([(x, 0), (x, H)], fill=(35, 37, 38), width=1)
    for y in range(0, H, 48):
        d.line([(0, y), (W, y)], fill=(35, 37, 38), width=1)

    # logo mark
    network_mark(d, 128, 146, scale=1.6)

    # wordmark
    f_word = ImageFont.truetype(SANS_B, 92)
    d.text((220, 100), "Akuiti", font=f_word, fill=PAPER)

    # eyebrow (mono, letterspaced manually)
    f_mono = ImageFont.truetype(MONO, 26)
    label = " ".join(mono_label.upper())
    d.text((88, 268), label, font=f_mono, fill=RED)

    # tagline
    f_tag = ImageFont.truetype(SANS_B, 58)
    d.text((84, 320), tagline[0], font=f_tag, fill=PAPER)
    d.text((84, 396), tagline[1], font=f_tag, fill=PAPER)
    d.text((84, 472), tagline[2], font=f_tag, fill=PAPER)

    # footer line
    f_sm = ImageFont.truetype(SANS, 28)
    d.text((84, 566), "Montréal, Québec  ·  English / Français  ·  akuiti.ca", font=f_sm, fill=(154, 158, 156))

    img.save(path, "PNG", optimize=True)
    print("wrote", path)


make("assets/og-en.png",
     ["Oracle licensing clarity,",
      "without the conflict",
      "of interest."],
     "independent oracle consulting")

make("assets/og-fr.png",
     ["Des licences Oracle limpides,",
      "sans conflit",
      "d'intérêts."],
     "conseils oracle indépendants")
