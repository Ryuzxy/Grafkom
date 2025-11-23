import pygame
import math

# Window settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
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
    'roda': 'circle',
    'atap rumah': 'triangle', 
    'lemari': 'square',
    'pintu': 'square',
    'jendela': 'square',
    'meja': 'square',
    'bola': 'circle'
}