# Este script genera los assets visuales del Buscaminas estilo pixel art.
# Ejecutar: python generate_assets.py
# Requiere: Pillow (pip install Pillow)

import os
from PIL import Image, ImageDraw

SIZE = 64
GRID = 16
PIXEL = SIZE // GRID  # 4

# Paleta estilo juego indie retro - colores suaves
C = {
    "transparent": (0, 0, 0, 0),
    "g_light":     (209, 213, 219),
    "g_med":       (156, 163, 175),
    "g_dark":      (107, 114, 128),
    "g_darker":    (75, 85, 99),
    "g_deep":      (55, 65, 81),
    "white":       (249, 250, 251),
    "offwhite":    (229, 231, 235),
    "blue":        (59, 130, 246),
    "blue_dark":   (37, 99, 235),
    "green":       (34, 197, 94),
    "green_dark":  (22, 163, 74),
    "red":         (239, 68, 68),
    "red_dark":    (185, 28, 28),
    "yellow":      (234, 179, 8),
    "yellow_dark": (202, 138, 4),
    "purple":      (168, 85, 247),
    "purple_dark": (147, 51, 234),
    "orange":      (249, 115, 22),
    "orange_dark": (234, 88, 12),
    "teal":        (20, 184, 166),
    "teal_dark":   (13, 148, 136),
    "black":       (31, 41, 55),
    "brown":       (120, 53, 15),
    "brown_light": (180, 83, 25),
    "pink":        (244, 114, 182),
    "confetti1":   (250, 204, 21),
    "confetti2":   (52, 211, 153),
    "confetti3":   (96, 165, 250),
    "bg_victory":  (6, 78, 59),
    "bg_defeat":   (127, 29, 29),
}

NUM_COLORS = {
    1: C["blue"],
    2: C["green"],
    3: C["red"],
    4: C["purple"],
    5: C["orange"],
    6: C["teal"],
    7: C["black"],
    8: C["g_dark"],
}

# --- Pixel art grids (16x16) ---

# Covered cell: raised 3D button, gray
COVERED = [
    [11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11],
    [11, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2,11],
    [11, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,11],
    [11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11],
]

# Discovered cell: sunken, light gray
DISCOVERED = [
    [ 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
    [ 4,99,99,99,99,99,99,99,99,99,99,99,99,99,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,13,13,13,13,13,13,13,13,13,13,13,13,99, 4],
    [ 4,99,99,99,99,99,99,99,99,99,99,99,99,99,99, 4],
    [ 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4],
]

# Mine: black bomb with fuse
MINE = [
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,15, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,15,15,15, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,14,14,14, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,14,14,14, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,12,12,12, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0,12,12,12,12,12,12,12, 0, 0, 0, 0, 0],
    [ 0, 0, 0,12,12,12,12,12,12,12,12,12, 0, 0, 0, 0],
    [ 0, 0,12,12,12,12,12,12,12,12,12,12,12, 0, 0, 0],
    [ 0, 0,12,12,12,12,12,12,12,12,12,12,12, 0, 0, 0],
    [ 0, 0,12,12,12,12,12,12,12,12,12,12,12, 0, 0, 0],
    [ 0, 0, 0,12,12,12,12,12,12,12,12,12, 0, 0, 0, 0],
    [ 0, 0, 0, 0,12,12,12,12,12,12,12, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0,12,12,12,12,12, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,12,12,12, 0, 0, 0, 0, 0, 0, 0],
]

# Add highlight to mine
MINE_HIGHLIGHT = {
    (9, 4): 13, (10, 4): 13, (9, 5): 13,
}

MINE_SPARK = {
    (2, 6): 6, (2, 7): 6, (3, 7): 6,
}

# Flag: red triangle on pole
FLAG = [
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,10,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0,10,10,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0,10,10,10,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0,10,10,10,10,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0,10,10,10,10,10,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0,10, 0, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0,10,10,10, 0, 0, 0, 0, 0, 0, 0],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

# --- Pixel font (6x8 grid for digits, 7x8 for letters) ---

DIGITS = {
    1: [
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
    ],
    2: [
        [0,3,3,3,0],
        [3,0,0,0,3],
        [0,0,0,0,3],
        [0,0,0,3,0],
        [0,0,3,0,0],
        [0,3,0,0,0],
        [3,0,0,0,0],
        [3,3,3,3,3],
    ],
    3: [
        [0,3,3,3,0],
        [3,0,0,0,3],
        [0,0,0,0,3],
        [0,0,0,3,0],
        [0,0,0,0,3],
        [3,0,0,0,3],
        [0,3,3,3,0],
        [0,0,0,0,0],
    ],
    4: [
        [0,0,0,3,0],
        [0,0,3,3,0],
        [0,3,0,3,0],
        [3,0,0,3,0],
        [3,3,3,3,3],
        [0,0,0,3,0],
        [0,0,0,3,0],
        [0,0,0,3,0],
    ],
    5: [
        [3,3,3,3,3],
        [3,0,0,0,0],
        [3,3,3,3,0],
        [0,0,0,0,3],
        [0,0,0,0,3],
        [3,0,0,0,3],
        [0,3,3,3,0],
        [0,0,0,0,0],
    ],
    6: [
        [0,0,3,3,0],
        [0,3,0,0,0],
        [3,0,0,0,0],
        [3,3,3,3,0],
        [3,0,0,0,3],
        [3,0,0,0,3],
        [0,3,3,3,0],
        [0,0,0,0,0],
    ],
    7: [
        [3,3,3,3,3],
        [0,0,0,0,3],
        [0,0,0,3,0],
        [0,0,0,3,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,3,0,0],
        [0,0,0,0,0],
    ],
    8: [
        [0,3,3,3,0],
        [3,0,0,0,3],
        [3,0,0,0,3],
        [0,3,3,3,0],
        [3,0,0,0,3],
        [3,0,0,0,3],
        [0,3,3,3,0],
        [0,0,0,0,0],
    ],
}

# --- Helper functions ---

def pixel_art(grid, palette, scale=PIXEL):
    """Convert a 16x16 grid of palette indices to a pixel art image."""
    h, w = len(grid), len(grid[0])
    img = Image.new("RGBA", (w * scale, h * scale), C["transparent"])
    pix = img.load()
    for y in range(h):
        for x in range(w):
            idx = grid[y][x]
            if idx is None or idx == 0 or idx == 99:
                if idx == 99:
                    color = C["transparent"]
                else:
                    continue
            else:
                color = palette.get(idx, C["g_med"])
            for dy in range(scale):
                for dx in range(scale):
                    pix[x * scale + dx, y * scale + dy] = color
    return img

def digit_grid(num, color):
    """Render a digit as a small pixel image with given color."""
    grid = DIGITS[num]
    h, w = len(grid), len(grid[0])
    scale = 4
    img = Image.new("RGBA", (w * scale, h * scale), C["transparent"])
    pix = img.load()
    for y in range(h):
        for x in range(w):
            if grid[y][x]:
                for dy in range(scale):
                    for dx in range(scale):
                        pix[x * scale + dx, y * scale + dy] = color
    return img

def letter_grid(letter, color):
    """Render a letter as pixel art."""
    LETTERS = {
        "G": [
            [0,1,1,1,0],
            [1,0,0,0,1],
            [1,0,0,0,0],
            [1,0,1,1,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [0,1,1,1,0],
            [0,0,0,0,0],
        ],
        "A": [
            [0,0,1,0,0],
            [0,1,0,1,0],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,1,1,1,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [0,0,0,0,0],
        ],
        "N": [
            [1,0,0,0,1],
            [1,1,0,0,1],
            [1,0,1,0,1],
            [1,0,0,1,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [0,0,0,0,0],
        ],
        "S": [
            [0,1,1,1,1],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [0,1,1,1,0],
            [0,0,0,0,1],
            [0,0,0,0,1],
            [1,1,1,1,0],
            [0,0,0,0,0],
        ],
        "T": [
            [1,1,1,1,1],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,0,0,0],
        ],
        "E": [
            [1,1,1,1,1],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,1,1,1,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,1,1,1,1],
            [0,0,0,0,0],
        ],
        "P": [
            [1,1,1,1,0],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,1,1,1,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [0,0,0,0,0],
        ],
        "R": [
            [1,1,1,1,0],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,1,1,1,0],
            [1,0,1,0,0],
            [1,0,0,1,0],
            [1,0,0,0,1],
            [0,0,0,0,0],
        ],
        "D": [
            [1,1,1,0,0],
            [1,0,0,1,0],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,1,0],
            [1,1,1,0,0],
            [0,0,0,0,0],
        ],
        "I": [
            [0,1,1,1,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,1,1,1,0],
            [0,0,0,0,0],
        ],
        "C": [
            [0,1,1,1,1],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [0,1,1,1,1],
            [0,0,0,0,0],
        ],
        "L": [
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,0,0,0,0],
            [1,1,1,1,1],
            [0,0,0,0,0],
        ],
        "O": [
            [0,1,1,1,0],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [0,1,1,1,0],
            [0,0,0,0,0],
        ],
        "V": [
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [1,0,0,0,1],
            [0,1,0,1,0],
            [0,0,1,0,0],
            [0,0,0,0,0],
        ],
    }
    grid = LETTERS.get(letter.upper())
    if not grid:
        return None
    h, w = len(grid), len(grid[0])
    scale = 4
    img = Image.new("RGBA", (w * scale, h * scale), C["transparent"])
    pix = img.load()
    for y in range(h):
        for x in range(w):
            if grid[y][x]:
                for dy in range(scale):
                    for dx in range(scale):
                        pix[x * scale + dx, y * scale + dy] = color
    return img

def make_button_bg(width, height, color, border_color, border_inner=None):
    """Create a rounded button background."""
    img = Image.new("RGBA", (width, height), C["transparent"])
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([0, 0, width-1, height-1], radius=6, fill=color)
    draw.rounded_rectangle([0, 0, width-1, height-1], radius=6, outline=border_color, width=2)
    # Light top edge for 3D effect
    draw.rounded_rectangle([2, 0, width-3, 2], radius=4, fill=border_inner or color)
    return img

def compose_centered(bg_w, bg_h, elements):
    """Compose several images centered on a background."""
    img = Image.new("RGBA", (bg_w, bg_h), C["transparent"])
    for elem in elements:
        e_img, offset_x, offset_y = elem
        img.paste(e_img, (offset_x, offset_y), e_img)
    return img

def paste_centered(bg, fg):
    """Paste fg centered on bg."""
    x = (bg.width - fg.width) // 2
    y = (bg.height - fg.height) // 2
    bg.paste(fg, (x, y), fg)
    return bg

def paste_grid_centered(bg, grid, palette, scale=PIXEL):
    """Render grid centered on bg."""
    h = len(grid)
    w = len(grid[0])
    img = pixel_art(grid, palette, scale)
    return paste_centered(bg, img)

def grid_palette(colors_dict):
    """Create a palette dict from color names."""
    return colors_dict

# --- Main generator ---

def generate_all(output_dir):
    assets_dir = os.path.join(output_dir, "assets")
    nums_dir = os.path.join(assets_dir, "numbers")
    vict_dir = os.path.join(assets_dir, "victory")
    def_dir = os.path.join(assets_dir, "defeat")
    btn_dir = os.path.join(assets_dir, "buttons")

    for d in [assets_dir, nums_dir, vict_dir, def_dir, btn_dir]:
        os.makedirs(d, exist_ok=True)

    # Palette for 16x16 grids
    pal = {
        1: C["g_light"],
        2: C["g_med"],
        3: C["g_dark"],
        4: C["g_darker"],
        5: C["g_deep"],
        6: C["red"],
        7: C["red_dark"],
        8: C["orange"],
        9: C["orange_dark"],
        10: C["red"],
        11: C["g_darker"],
        12: C["black"],
        13: C["offwhite"],
        14: C["brown"],
        15: C["brown_light"],
    }

    print("Generando assets...")

    # 1. Covered cell
    img = pixel_art(COVERED, pal)
    img.save(os.path.join(assets_dir, "covered.png"))
    print("  covered.png OK")

    # 2. Discovered cell
    disc_pal = {
        1: C["g_light"],
        2: C["white"],
        3: C["g_dark"],
        4: C["g_darker"],
        13: C["offwhite"],
        99: None,
    }
    img = pixel_art(DISCOVERED, disc_pal)
    img.save(os.path.join(assets_dir, "discovered.png"))
    print("  discovered.png OK")

    # 3. Mine
    mine_pal = dict(pal)
    mine_pal.update(MINE_HIGHLIGHT)
    mine_pal.update(MINE_SPARK)
    # Manually add highlight and spark
    h, w = 16, 16
    scale = 4
    img = Image.new("RGBA", (w * scale, h * scale), C["transparent"])
    pix = img.load()
    base_grid = [row[:] for row in MINE]
    for (y, x), idx in MINE_HIGHLIGHT.items():
        base_grid[y][x] = idx
    for (y, x), idx in MINE_SPARK.items():
        base_grid[y][x] = idx
    for y in range(h):
        for x in range(w):
            idx = base_grid[y][x]
            if idx == 0:
                continue
            color = mine_pal.get(idx, C["g_med"])
            for dy in range(scale):
                for dx in range(scale):
                    pix[x * scale + dx, y * scale + dy] = color
    img.save(os.path.join(assets_dir, "mine.png"))
    print("  mine.png OK")

    # 4. Flag
    flag_pal = {
        10: C["red"],
        3: C["g_dark"],
    }
    img = pixel_art(FLAG, flag_pal)
    img.save(os.path.join(assets_dir, "flag.png"))
    print("  flag.png OK")

    # 5. Numbers 1-8
    for num in range(1, 9):
        bg = Image.new("RGBA", (SIZE, SIZE), C["transparent"])
        # On discovered cell background
        disc_bg = pixel_art(DISCOVERED, disc_pal)
        bg.paste(disc_bg, (0, 0), disc_bg)
        # Draw digit
        digit = digit_grid(num, NUM_COLORS[num])
        paste_centered(bg, digit)
        bg.save(os.path.join(nums_dir, f"{num}.png"))
        print(f"  numbers/{num}.png OK")

    # 6. Victory banner
    vict_img = Image.new("RGBA", (SIZE * 6, SIZE), C["transparent"])
    # Draw stars/confetti
    draw = ImageDraw.Draw(vict_img)
    confetti_pos = [
        (10, 10), (45, 5), (80, 15), (130, 8), (180, 12),
        (230, 6), (280, 14), (300, 8), (340, 10), (20, 45),
        (100, 50), (200, 48), (290, 52), (350, 47), (370, 10),
    ]
    for i, (cx, cy) in enumerate(confetti_pos):
        c = [C["confetti1"], C["confetti2"], C["confetti3"],
             C["pink"], C["yellow"], C["teal"]][i % 6]
        draw.rectangle([cx, cy, cx+4, cy+4], fill=c)

    # GANASTE text
    text_colors = [C["green"], C["green_dark"]]
    text = "GANASTE"
    x_offset = 20
    for ch in text:
        lg = letter_grid(ch, text_colors[0])
        if lg:
            vict_img.paste(lg, (x_offset, 12), lg)
            x_offset += lg.width + 2
    vict_img.save(os.path.join(vict_dir, "banner.png"))
    print("  victory/banner.png OK")

    # 7. Defeat banner
    def_img = Image.new("RGBA", (SIZE * 6, SIZE), C["transparent"])
    draw = ImageDraw.Draw(def_img)
    # Dark background overlay
    draw.rectangle([0, 0, def_img.width-1, def_img.height-1],
                   fill=(127, 29, 29, 180))

    # PERDISTE text
    text = "PERDISTE"
    x_offset = 15
    for ch in text:
        lg = letter_grid(ch, C["white"])
        if lg:
            def_img.paste(lg, (x_offset, 14), lg)
            x_offset += lg.width + 2

    # Small mine icon at the end
    mine_small = pixel_art(MINE, mine_pal, 3)
    def_img.paste(mine_small, (x_offset + 8, 8), mine_small)
    def_img.save(os.path.join(def_dir, "banner.png"))
    print("  defeat/banner.png OK")

    # 8. Buttons
    btn_texts = {"iniciar": "INICIAR", "reintentar": "REINTENTAR", "salir": "SALIR", "volver": "VOLVER"}
    for key, label in btn_texts.items():
        text_width = len(label) * 24  # ~24px per letter including gap
        bw, bh = max(text_width + 40, 120), 48
        btn = make_button_bg(bw, bh, C["g_med"], C["g_dark"], C["g_light"])
        draw = ImageDraw.Draw(btn)
        # Text using letter grids
        total_w = 0
        letters = []
        for ch in label:
            lg = letter_grid(ch, C["white"])
            if lg:
                letters.append(lg)
                total_w += lg.width + 2
        total_w -= 2
        x_off = (bw - total_w) // 2
        for lg in letters:
            btn.paste(lg, (x_off, (bh - lg.height) // 2), lg)
            x_off += lg.width + 2
        btn.save(os.path.join(btn_dir, f"{key}.png"))
        print(f"  buttons/{key}.png OK")

    # 9. Sprite sheet
    sprite_order = [
        ("covered", "covered.png"),
        ("discovered", "discovered.png"),
        ("mine", "mine.png"),
        ("flag", "flag.png"),
    ]
    for n in range(1, 9):
        sprite_order.append((f"num_{n}", f"numbers/{n}.png"))
    sprite_order.append(("victory", "victory/banner.png"))
    sprite_order.append(("defeat", "defeat/banner.png"))

    sheet = Image.new("RGBA", (SIZE * 4, SIZE * 4), (30, 30, 35))
    for i, (name, rel_path) in enumerate(sprite_order):
        fp = os.path.join(assets_dir, rel_path)
        if os.path.exists(fp):
            sp = Image.open(fp)
            col = i % 4
            row = i // 4
            sheet.paste(sp, (col * SIZE, row * SIZE), sp)
    sheet.save(os.path.join(assets_dir, "spritesheet.png"))
    print("  spritesheet.png OK")

    print(f"\nAssets generados en: {assets_dir}")
    print("Total:", sum(len(files) for _, _, files in os.walk(assets_dir)), "archivos")

if __name__ == "__main__":
    import sys
    base = os.path.dirname(os.path.abspath(__file__))
    generate_all(base)
