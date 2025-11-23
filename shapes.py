import math
import cairo
import pygame
from config import COLORS

class ShapeRenderer:
    @staticmethod
    def create_cairo_surface(width, height):
        """Create Cairo surface that can be converted to Pygame surface"""
        return cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
    
    @staticmethod
    def cairo_to_pygame(cairo_surface):
        """Convert Cairo surface to Pygame surface"""
        buf = cairo_surface.get_data()
        return pygame.image.frombuffer(buf, (cairo_surface.get_width(), cairo_surface.get_height()), "BGRA")
    
    @staticmethod
    def draw_circle(ctx, x, y, radius, color, filled=True):
        """Draw a circle with Cairo"""
        ctx.arc(x, y, radius, 0, 2 * math.pi)
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    
    @staticmethod
    def draw_square(ctx, x, y, size, color, filled=True):
        """Draw a square with Cairo"""
        ctx.rectangle(x - size/2, y - size/2, size, size)
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    
    @staticmethod
    def draw_triangle(ctx, x, y, size, color, filled=True):
        """Draw a triangle with Cairo"""
        height = size * math.sqrt(3) / 2
        ctx.move_to(x, y - height/2)
        ctx.line_to(x - size/2, y + height/2)
        ctx.line_to(x + size/2, y + height/2)
        ctx.close_path()
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    
    @staticmethod
    def draw_rounded_rect(ctx, x, y, width, height, radius, color):
        """Draw rounded rectangle for buttons"""
        ctx.move_to(x + radius, y)
        ctx.line_to(x + width - radius, y)
        ctx.arc(x + width - radius, y + radius, radius, -math.pi/2, 0)
        ctx.line_to(x + width, y + height - radius)
        ctx.arc(x + width - radius, y + height - radius, radius, 0, math.pi/2)
        ctx.line_to(x + radius, y + height)
        ctx.arc(x + radius, y + height - radius, radius, math.pi/2, math.pi)
        ctx.line_to(x, y + radius)
        ctx.arc(x + radius, y + radius, radius, math.pi, 3*math.pi/2)
        ctx.close_path()
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        ctx.fill()

class GameShape:
    def __init__(self, shape_type, color, size=80):
        self.shape_type = shape_type  # 'circle', 'square', 'triangle'
        self.color = color
        self.size = size
    
    def render_to_surface(self, width=100, height=100):
        """Render shape to Pygame surface via Cairo"""
        surface = ShapeRenderer.create_cairo_surface(width, height)
        ctx = cairo.Context(surface)
        
        # Clear with transparent background
        ctx.set_source_rgba(0, 0, 0, 0)
        ctx.paint()
        
        center_x, center_y = width // 2, height // 2
        
        # Draw the shape
        if self.shape_type == 'circle':
            ShapeRenderer.draw_circle(ctx, center_x, center_y, self.size//2, self.color)
        elif self.shape_type == 'square':
            ShapeRenderer.draw_square(ctx, center_x, center_y, self.size, self.color)
        elif self.shape_type == 'triangle':
            ShapeRenderer.draw_triangle(ctx, center_x, center_y, self.size, self.color)
        
        return ShapeRenderer.cairo_to_pygame(surface)