import pygame
import cairo
from config import COLORS, SCREEN_WIDTH, SCREEN_HEIGHT
from shapes import ShapeRenderer, GameShape

class UIManager:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        # Load sounds (optional)
        self.sounds = {}
        try:
            self.sounds['correct'] = pygame.mixer.Sound('assets/sounds/correct.wav')
            self.sounds['wrong'] = pygame.mixer.Sound('assets/sounds/wrong.wav')
        except:
            print("Sound files not found, continuing without audio")
    
    def draw_background(self):
        """Draw background with gradient or solid color"""
        self.screen.fill(COLORS['background'])
    
    def draw_question_area(self, question):
        """Draw the target shape and question text"""
        # Question text
        question_text = f"Cocokkan bentuk dan warna ini!"
        text_surface = self.font_large.render(question_text, True, COLORS['text'])
        self.screen.blit(text_surface, (SCREEN_WIDTH//2 - text_surface.get_width()//2, 30))
        
        # Render target shape
        target_shape = GameShape(question.target_shape, question.target_color, 120)
        shape_surface = target_shape.render_to_surface(200, 200)
        self.screen.blit(shape_surface, (SCREEN_WIDTH//2 - 100, 100))
        
        # Timer bar
        time_ratio = question.time_remaining / question.time_limit
        pygame.draw.rect(self.screen, COLORS['gray'], (100, 320, 600, 20))
        time_color = COLORS['success'] if time_ratio > 0.3 else COLORS['warning']
        pygame.draw.rect(self.screen, time_color, (100, 320, 600 * time_ratio, 20))
    
    def draw_options(self, question, game_logic):
        """Draw answer options as buttons"""
        option_height = 80
        option_width = 600
        start_y = 370
        
        for i, option in enumerate(question.options):
            y_pos = start_y + i * (option_height + 15)
            
            # Button background
            button_color = COLORS['primary']
            if option == question.selected_answer:
                button_color = COLORS['success'] if question.check_answer(option) else COLORS['warning']
            
            # Create button surface with Cairo for rounded corners
            button_surface = self.create_button_surface(option_width, option_height, button_color, option)
            self.screen.blit(button_surface, (SCREEN_WIDTH//2 - option_width//2, y_pos))
    
    def create_button_surface(self, width, height, color, text):
        """Create a rounded button surface with Cairo"""
        surface = ShapeRenderer.create_cairo_surface(width, height)
        ctx = cairo.Context(surface)
        
        # Draw rounded rectangle
        ShapeRenderer.draw_rounded_rect(ctx, 0, 0, width, height, 20, color)
        
        # Convert to Pygame surface
        pygame_surface = ShapeRenderer.cairo_to_pygame(surface)
        
        # Add text
        text_surface = self.font_medium.render(text, True, COLORS['white'])
        text_rect = text_surface.get_rect(center=(width//2, height//2))
        
        final_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        final_surface.blit(pygame_surface, (0, 0))
        final_surface.blit(text_surface, text_rect)
        
        return final_surface
    
    def draw_feedback(self, game_logic):
        """Draw feedback message"""
        if game_logic.feedback_timer > 0 and game_logic.feedback:
            # Semi-transparent background
            s = pygame.Surface((SCREEN_WIDTH, 60), pygame.SRCALPHA)
            s.fill((255, 255, 255, 200))
            self.screen.blit(s, (0, SCREEN_HEIGHT - 100))
            
            # Feedback text
            text_surface = self.font_medium.render(game_logic.feedback, True, COLORS['text'])
            self.screen.blit(text_surface, (SCREEN_WIDTH//2 - text_surface.get_width()//2, SCREEN_HEIGHT - 80))
    
    def draw_score(self, game_logic):
        """Draw score and streak"""
        score_text = f"Score: {game_logic.score}"
        streak_text = f"Streak: {game_logic.correct_streak}"
        
        score_surface = self.font_small.render(score_text, True, COLORS['text'])
        streak_surface = self.font_small.render(streak_text, True, COLORS['text'])
        
        self.screen.blit(score_surface, (20, 20))
        self.screen.blit(streak_surface, (20, 60))
    
    def check_option_click(self, pos, question):
        """Check if an option button was clicked"""
        option_height = 80
        option_width = 600
        start_y = 370
        
        for i, option in enumerate(question.options):
            y_pos = start_y + i * (option_height + 15)
            button_rect = pygame.Rect(SCREEN_WIDTH//2 - option_width//2, y_pos, option_width, option_height)
            
            if button_rect.collidepoint(pos):
                return option
        
        return None
    
    def play_sound(self, sound_type):
        """Play feedback sound"""
        if sound_type in self.sounds:
            self.sounds[sound_type].play()