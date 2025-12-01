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
    def draw_rectangle(ctx, x, y, width, height, color, filled=True):
        """Draw a rectangle with Cairo"""
        ctx.rectangle(x, y, width, height)
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    @staticmethod
    def draw_star(ctx, x, y, radius, color, filled=True):
        """Draw a star with Cairo"""
        points = []
        for i in range(10):
            angle = i * math.pi / 5
            r = radius if i % 2 == 0 else radius / 2
            px = x + r * math.sin(angle)
            py = y - r * math.cos(angle)
            points.append((px, py))
        
        ctx.move_to(points[0][0], points[0][1])
        for px, py in points[1:]:
            ctx.line_to(px, py)
        ctx.close_path()
        
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    
    @staticmethod
    def draw_heart(ctx, x, y, size, color, filled=True):
        """Draw a heart shape with Cairo"""
        top_curve_radius = size / 4
        bottom_point_y = y + size / 2
        
        ctx.move_to(x, bottom_point_y)
        ctx.curve_to(x - size / 2, y + size / 4, x - size / 2, y - top_curve_radius, x, y - top_curve_radius)
        ctx.curve_to(x + size / 2, y - top_curve_radius, x + size / 2, y + size / 4, x, bottom_point_y)
        ctx.close_path()
        
        ctx.set_source_rgb(color[0]/255.0, color[1]/255.0, color[2]/255.0)
        if filled:
            ctx.fill()
        else:
            ctx.set_line_width(3)
            ctx.stroke()
    
    @staticmethod
    def draw_hexagon(ctx, x, y, radius, color, filled=True):
        """Draw a hexagon with Cairo"""
        ctx.move_to(x + radius, y)
        for i in range(1, 6):
            angle = i * (2 * math.pi / 6)
            px = x + radius * math.cos(angle)
            py = y + radius * math.sin(angle)
            ctx.line_to(px, py)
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
        elif self.shape_type == 'rectangle':
            ShapeRenderer.draw_rectangle(ctx, center_x - self.size//2, center_y - self.size//2, self.size, self.size, self.color)
        elif self.shape_type == 'star':
            ShapeRenderer.draw_star(ctx, center_x, center_y, self.size//2, self.color)
        elif self.shape_type == 'heart':
            ShapeRenderer.draw_heart(ctx, center_x, center_y, self.size, self.color)
        elif self.shape_type == 'hexagon':
            ShapeRenderer.draw_hexagon(ctx, center_x, center_y, self.size//2, self.color)
        
        return ShapeRenderer.cairo_to_pygame(surface)