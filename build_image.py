#!/usr/bin/env python3
"""Draw the Friday 4 December 2026 world-news poster as a 1024 square PNG.

Every headline below comes from the day's reporting; the script lays it out
with Pillow so the date and the wording are exactly as written here.
"""
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

CANVAS = (1024, 1024)
THEME = {
    "page": (13, 27, 46),
    "panel": (23, 42, 66),
    "edge": (52, 84, 122),
    "ink": (240, 244, 248),
    "soft": (178, 193, 208),
    "gold": (232, 184, 75),
    "strip": (17, 34, 56),
    "faint": (120, 140, 165),
}
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

STORIES = [
    {
        "tag": "USA  ·  POLITICS",
        "colour": (36, 96, 160),
        "head": "Senate passes Epstein files bill",
        "body": "Senate unanimously approves forcing release of more "
                "Epstein files; Trump signing uncertain.",
        "credit": "Reuters",
    },
    {
        "tag": "USA  ·  TECH",
        "colour": (178, 84, 58),
        "head": "Senators grill Nvidia chief Huang",
        "body": "Jensen Huang grilled over China ties and an affair with "
                "an alleged Chinese spy; his top lawyer contradicted him.",
        "credit": "Reuters",
    },
    {
        "tag": "WAR  ·  UKRAINE",
        "colour": (158, 62, 62),
        "head": "Russian strike kills 4 at Kyiv mall",
        "body": "A missile hits a Kyiv shopping mall, killing four after "
                "days of deadly attacks.",
        "credit": "Reuters",
    },
    {
        "tag": "INDIA  ·  POLITICS",
        "colour": (120, 88, 150),
        "head": "India passes delimitation law",
        "body": "Parliament passes bills expanding legislatures, with a "
                "33% women's quota; the Lok Sabha grows 790 to 850 seats.",
        "credit": "Reuters",
    },
    {
        "tag": "AFRICA  ·  DIPLOMACY",
        "colour": (46, 110, 92),
        "head": "UAE quits Quad on Sudan",
        "body": "UAE withdraws from the international group on the Sudan "
                "conflict, citing differences over the peace approach.",
        "credit": "Jagran Josh",
    },
    {
        "tag": "AFRICA  ·  AID",
        "colour": (36, 110, 160),
        "head": "UN seeks $2.8bn to fight hunger",
        "body": "Guterres appeals for $2.8bn to tackle famine risk in the "
                "Horn of Africa.",
        "credit": "UN / Jagran Josh",
    },
]


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, face, limit):
    """Split text into lines no wider than limit, word by word."""
    out = []
    words = text.split()
    pos = 0
    while pos < len(words):
        line = words[pos]
        pos += 1
        while pos < len(words):
            longer = line + " " + words[pos]
            if draw.textlength(longer, font=face) > limit:
                break
            line = longer
            pos += 1
        out.append(line)
    return out


def tag_pill(draw, x, y, label, colour):
    face = load_font(SANS_BOLD, 19)
    wide = draw.textlength(label, font=face)
    draw.rounded_rectangle(
        [x, y, x + wide + 24, y + 30], radius=15, fill=colour
    )
    draw.text((x + 12, y + 5), label, font=face, fill=(255, 255, 255))


def story_card(draw, x, y, wide, high, story):
    draw.rounded_rectangle(
        [x, y, x + wide, y + high], radius=14, fill=THEME["panel"],
        outline=THEME["edge"], width=2,
    )
    draw.rounded_rectangle(
        [x, y + 14, x + 6, y + high - 14], radius=3, fill=THEME["gold"]
    )
    inner = x + 24
    tag_pill(draw, inner, y + 16, story["tag"], story["colour"])
    head_face = load_font(SANS_BOLD, 27)
    lines = fit_lines(draw, story["head"], head_face, wide - 48)
    ty = y + 58
    for ln in lines[:2]:
        draw.text((inner, ty), ln, font=head_face, fill=THEME["ink"])
        ty += 33
    body_face = load_font(SANS, 21)
    body = fit_lines(draw, story["body"], body_face, wide - 48)
    ty += 6
    room = max(1, ((y + high - 34) - ty) // 26)
    for ln in body[:room]:
        draw.text((inner, ty), ln, font=body_face, fill=THEME["soft"])
        ty += 26
    draw.text(
        (inner, y + high - 28), "Source: " + story["credit"],
        font=load_font(SANS, 16), fill=THEME["faint"],
    )


def render():
    img = Image.new("RGB", CANVAS, THEME["page"])
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CANVAS[0], 8], fill=THEME["gold"])
    d.text(
        (36, 34), "THE WORLD IN ONE PICTURE",
        font=load_font(SANS_BOLD, 22), fill=THEME["gold"],
    )
    d.text(
        (36, 62), "THE WORLD TODAY",
        font=load_font(SANS_BOLD, 66), fill=THEME["ink"],
    )
    d.text(
        (36, 136), "Friday, December 4, 2026",
        font=load_font(SANS, 30), fill=THEME["soft"],
    )
    d.line([36, 182, CANVAS[0] - 36, 182], fill=THEME["edge"], width=2)
    gx, gy = 36, 196
    cw, ch, gap = 464, 228, 20
    for i, story in enumerate(STORIES):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        story_card(d, x, y, cw, ch, story)
    fy = gy + 3 * ch + 2 * gap + 12
    d.rounded_rectangle(
        [36, fy, CANVAS[0] - 36, fy + 68], radius=12,
        fill=THEME["strip"], outline=THEME["edge"], width=1,
    )
    d.text(
        (56, fy + 8), "ALSO TODAY",
        font=load_font(SANS_BOLD, 19), fill=THEME["gold"],
    )
    d.text(
        (56, fy + 34),
        "Bitcoin falls ~14%, crypto below $2tn  ·  Nepal flood toll "
        "5,366  ·  Record El Niño to peak Dec–Jan",
        font=load_font(SANS, 18), fill=THEME["soft"],
    )
    img.save("news.png")
    print("poster written:", img.size)


render()
