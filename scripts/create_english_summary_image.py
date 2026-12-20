#!/usr/bin/env python3
"""Create a clean English version of the research-summary diagram."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "assets" / "images" / "en_diagram-summary-01.jpg"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
NAVY = "#17205f"
RED = "#c52f43"
GREEN = "#3e7d58"
BLUE = "#2879a6"
PURPLE = "#7956a5"
OLIVE = "#7a7e32"
INK = "#20263a"
LIGHT = "#f7f8fc"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REGULAR, size)


def centered(draw, box, text, size, fill=INK, bold=False):
    f = font(size, bold)
    lines = text.split("\n")
    heights = [draw.textbbox((0, 0), line, font=f)[3] - draw.textbbox((0, 0), line, font=f)[1] for line in lines]
    total = sum(heights) + 4 * (len(lines) - 1)
    x0, y0, x1, y1 = box
    y = y0 + (y1 - y0 - total) / 2
    for line, height in zip(lines, heights):
        bbox = draw.textbbox((0, 0), line, font=f)
        w = bbox[2] - bbox[0]
        draw.text(((x0 + x1 - w) / 2, y), line, font=f, fill=fill)
        y += height + 4


def card(draw, box, title, bullets, color, title_size=24, bullet_size=16):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=18, fill="#ffffff", outline=color, width=3)
    draw.text((x0 + 28, y0 + 18), title, font=font(title_size, True), fill=color)
    y = y0 + 62
    for bullet in bullets:
        draw.ellipse((x0 + 30, y + 7, x0 + 38, y + 15), fill=color)
        draw.text((x0 + 50, y), bullet, font=font(bullet_size), fill=INK)
        y += 34


def mini_icon(draw, box, kind, color):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    if kind == "eye":
        draw.arc((x0, cy - 16, x1, cy + 16), 200, 340, fill=color, width=4)
        draw.arc((x0, cy - 16, x1, cy + 16), 20, 160, fill=color, width=4)
        draw.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), outline=color, width=3)
    elif kind == "ruler":
        draw.rounded_rectangle((x0 + 5, cy - 13, x1 - 5, cy + 13), radius=5, fill="#eef4f8", outline=color, width=3)
        for i in range(6):
            x = x0 + 16 + i * 13
            draw.line((x, cy - 11, x, cy - 2), fill=color, width=2)
    elif kind == "graph":
        draw.line((x0 + 8, y1 - 8, x1 - 8, y1 - 8), fill=color, width=3)
        draw.line((x0 + 8, y1 - 8, x0 + 8, y0 + 8), fill=color, width=3)
        draw.line((x0 + 10, y1 - 18, cx - 5, cy, x1 - 10, y0 + 16), fill=color, width=3)
    elif kind == "atom":
        for angle in (0, 60, 120):
            draw.arc((x0 + 2, y0 + 8, x1 - 2, y1 - 8), angle, angle + 180, fill=color, width=3)
        draw.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=color)
    elif kind == "thermometer":
        draw.line((cx, y0 + 8, cx, y1 - 18), fill=color, width=7)
        draw.ellipse((cx - 15, y1 - 32, cx + 15, y1 - 2), fill="#ffffff", outline=color, width=4)
        draw.ellipse((cx - 8, y1 - 25, cx + 8, y1 - 9), fill=RED)
    elif kind == "globe":
        draw.ellipse((x0 + 5, y0 + 5, x1 - 5, y1 - 5), outline=color, width=3)
        draw.ellipse((cx - 18, y0 + 5, cx + 18, y1 - 5), outline=color, width=2)
        draw.line((x0 + 8, cy, x1 - 8, cy), fill=color, width=2)


def main():
    image = Image.new("RGB", (1500, 1000), "#ffffff")
    draw = ImageDraw.Draw(image)

    # Header
    draw.text((46, 24), "FROM HEAT TO DATA", font=font(30, True), fill=RED)
    draw.text((46, 62), "Understanding the world through science", font=font(41, True), fill=NAVY)
    draw.line((46, 118, 1454, 118), fill="#dde2ef", width=2)

    # Left reference cards
    card(draw, (35, 150, 470, 490), "Observe phenomena",
         ["Turn with heat", "Move with temperature differences",
          "Generate electricity by rotation", "Cool down when reversed"], RED)
    card(draw, (35, 520, 470, 865), "Think with numbers and data",
         ["Look at units", "Accumulate exponents",
          "Find relationships from graphs", "Optimize within constraints"], BLUE)

    # Add compact icons to the left cards
    mini_icon(draw, (398, 205, 448, 255), "eye", RED)
    mini_icon(draw, (398, 575, 448, 625), "ruler", BLUE)
    mini_icon(draw, (398, 655, 448, 705), "graph", BLUE)
    mini_icon(draw, (398, 735, 448, 785), "atom", BLUE)
    mini_icon(draw, (398, 815, 448, 865), "globe", BLUE)

    # Top of cycle
    card(draw, (530, 145, 870, 300), "Observe & notice",
         ["Ask what does not fit", "Observe phenomena"], RED)
    card(draw, (930, 145, 1280, 300), "Measure",
         ["Temperature", "Voltage and current"], GREEN)
    mini_icon(draw, (1288, 155, 1338, 205), "thermometer", GREEN)

    # Right and bottom cards
    card(draw, (1110, 330, 1465, 500), "Think with numbers",
         ["Units and scales", "Ratios and exponents"], BLUE)
    card(draw, (1110, 625, 1465, 795), "Visualize",
         ["Graphs", "Figures and patterns"], PURPLE)
    card(draw, (805, 690, 1075, 855), "Discover relationships",
         ["Connections", "Laws and models"], "#1b568c", title_size=20)
    card(draw, (520, 625, 790, 795), "Design materials",
         ["Set constraints", "Optimize"], OLIVE)
    card(draw, (520, 330, 790, 500), "Connect to society",
         ["Space and disasters", "Energy"], "#8f326c")

    # Central science concept
    draw.ellipse((790, 330, 1120, 660), fill="#ffffff", outline=NAVY, width=5)
    draw.arc((790, 330, 1120, 660), 205, 335, fill=RED, width=12)
    draw.arc((790, 330, 1120, 660), 20, 150, fill=GREEN, width=12)
    draw.arc((790, 330, 1120, 660), 150, 205, fill=PURPLE, width=12)
    centered(draw, (830, 410, 1080, 590),
             "SHAPE THE FUTURE\nTHROUGH SCIENCE", 30, fill=NAVY, bold=True)

    # Bottom banner
    draw.rounded_rectangle((35, 890, 1465, 975), radius=16,
                           fill="#f7f8fc", outline="#dfe3ef", width=2)
    centered(draw, (55, 905, 1445, 965),
             "Turn curiosity into numbers, data and phenomena — that is the power of science.",
             25, fill=NAVY, bold=True)

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    image.save(TARGET, quality=95)
    print(f"Created {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
