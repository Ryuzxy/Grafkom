import pygame
import math

# Window settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
FPS = 60

# Colors (RGB)
COLORS = {
    'background': (240, 248, 255),  # Alice Blue
    'primary': (70, 130, 180),      # Steel Blue
    'secondary': (255, 105, 97),    # Coral
    'success': (106, 190, 106),     # Mint Green
    'warning': (255, 203, 107),     # Peach
    'text': (50, 50, 50),
    'white': (255, 255, 255),
    'black': (30, 30, 30),
    'gray': (200, 200, 200)
}

# Game settings
QUESTION_TIME = 15  # seconds per question
LEVELS_FILE = "assets/levels.json"

# Shape colors (for target shapes)
SHAPE_COLORS = [
    (255, 0, 0),      # Red
    (0, 0, 255),      # Blue  
    (0, 255, 0),      # Green
    (255, 255, 0),    # Yellow
    (255, 0, 255),    # Magenta
    (0, 255, 255),    # Cyan
]

# Object options with their associated shapes
OBJECTS = {
    'lingkaran': 'circle',
    'segitiga': 'triangle', 
    'persegi': 'square',
    'persegi_panjang': 'rectangle',
    'bintang': 'star',
    'hati': 'heart',
    'segienam': 'hexagon',
}

# Object definitions dengan area crop
OBJECT_DEFINITIONS = [
    {
        'name': 'mobil',
        'image_path': 'assets/images/objects/car.png',
        'parts': [
            {'name': 'roda', 'rect': (50, 120, 80, 80), 'correct_color': (30, 30, 30)},
            {'name': 'kaca', 'rect': (120, 60, 180, 80), 'correct_color': (150, 200, 255)},
            {'name': 'lampu', 'rect': (350, 80, 60, 40), 'correct_color': (255, 255, 200)}
        ]
    },
    {
        'name': 'rumah', 
        'image_path': 'assets/images/objects/house.png',
        'parts': [
            {'name': 'atap', 'rect': (80, 40, 240, 100), 'correct_color': (200, 50, 50)},
            {'name': 'pintu', 'rect': (180, 180, 80, 120), 'correct_color': (150, 100, 50)},
            {'name': 'jendela', 'rect': (100, 200, 60, 60), 'correct_color': (200, 230, 255)}
        ]
    }
]

# UI positions
OBJECT_DISPLAY_POS = (SCREEN_WIDTH // 2, 150)
PART_DISPLAY_POS = (SCREEN_WIDTH // 2, 320)
OPTIONS_START_POS = (SCREEN_WIDTH // 2, 450)