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
        # menu helper rects
        self.menu_buttons = []
        self.howto_back_rect = None

    def draw_background(self):
        """Draw background with gradient or solid color"""
        self.screen.fill(COLORS['background'])
    
    def draw_question_area(self, question):
        option_height = 80
        option_width = 100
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
        
        x = 100 + 600  
        y = SCREEN_HEIGHT - option_height - 50  
        btn_surf = self.create_button_surface(option_width, option_height, COLORS['primary'], "Kembali")
        self.screen.blit(btn_surf, (x, y))
        self.menu_back_rect = pygame.Rect(x, y, option_width, option_height)
    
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
    
    def draw_main_menu(self):
        """Draw the main menu with buttons: Mulai / Cara Bermain / Keluar"""
        self.draw_background()
        title_text = "ShapeMatch"
        subtitle_text = "Game Edukasi Bentuk & Warna"
        title_surface = self.font_large.render(title_text, True, COLORS['text'])
        sub_surface = self.font_medium.render(subtitle_text, True, COLORS['text'])
        self.screen.blit(title_surface, (SCREEN_WIDTH//2 - title_surface.get_width()//2, 60))
        self.screen.blit(sub_surface, (SCREEN_WIDTH//2 - sub_surface.get_width()//2, 120))

        buttons = ['Mulai', 'Cara Bermain', 'Keluar']
        button_w, button_h = 400, 70
        start_y = 220
        self.menu_buttons = []
        for i, label in enumerate(buttons):
            y = start_y + i * (button_h + 18)
            btn_surf = self.create_button_surface(button_w, button_h, COLORS['primary'], label)
            x = SCREEN_WIDTH//2 - button_w//2
            self.screen.blit(btn_surf, (x, y))
            self.menu_buttons.append(pygame.Rect(x, y, button_w, button_h))
        
        

    def handle_main_menu_click(self, pos):
        """Return action: 'start', 'howto', 'quit' or None"""
        if not self.menu_buttons:
            return None
        actions = ['start', 'howto', 'quit']
        for i, rect in enumerate(self.menu_buttons):
            if rect.collidepoint(pos):
                return actions[i]
        return None

    def draw_howto(self):
        """Draw a simple 'how to play' screen with a back button"""
        self.draw_background()
        header = "Cara Bermain"
        lines = [
            "- Cocokkan bentuk target dengan nama objek yang sesuai.",
            "- Klik salah satu opsi sebelum waktu habis.",
            "- Dapatkan poin dan bonus streak jika benar berturut-turut.",
            "",
            "Tekan 'Kembali' untuk kembali ke menu utama."
        ]
        header_surf = self.font_large.render(header, True, COLORS['text'])
        self.screen.blit(header_surf, (SCREEN_WIDTH//2 - header_surf.get_width()//2, 40))

        y = 120
        for line in lines:
            surf = self.font_medium.render(line, True, COLORS['text'])
            self.screen.blit(surf, (80, y))
            y += 42

        # Back button
        btn_w, btn_h = 220, 56
        back_surf = self.create_button_surface(btn_w, btn_h, COLORS['primary'], "Kembali")
        bx = SCREEN_WIDTH - btn_w - 40
        by = SCREEN_HEIGHT - btn_h - 40
        self.screen.blit(back_surf, (bx, by))
        self.howto_back_rect = pygame.Rect(bx, by, btn_w, btn_h)

    def handle_howto_click(self, pos):
        if self.howto_back_rect and self.howto_back_rect.collidepoint(pos):
            return 'back'
        return None
    
    def reset_ui(self):
        """Clear UI state for menus / back buttons."""
        self.menu_buttons = []
        self.howto_back_rect = None
        self.menu_back_rect = None

    def back_to_main_menu(self):
        """Reset menu state"""
        self.menu_buttons = []
        self.howto_back_rect = None
        self.show_howto = False
        self.show_main_menu = True
        self.draw_main_menu()
        self.play_sound('menu')

        # Reset game logic
        self.game_logic.reset()
        self.game_logic.start_new_game()
        
        # Reset score and streak
        self.game_logic.score = 0
        self.game_logic.correct_streak = 0
        self.game_logic.questions_answered = 0
        self.game_logic.feedback = ""
        self.game_logic.feedback_timer = 0.0
        self.game_logic.generate_new_question()
        
        self.play_sound('menu')
        self.game_logic.reset()
        self.game_logic.start_new_game()
        self.game_logic.score = 0
        self.game_logic.correct_streak = 0
        self.game_logic.questions_answered = 0
        self.game_logic.feedback = ""
        self.game_logic.feedback_timer = 0.0
        self.game_logic.generate_new_question()
        
    def handle_menu_back_click(self, pos):
        """Check if the back button was clicked"""
        if self.menu_back_rect and self.menu_back_rect.collidepoint(pos):
            return 'back'
        return None
    
    def handle_events(self):
        """Handle user input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                # handle keyboard input
                pass
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # handle mouse click
                pos = pygame.mouse.get_pos()
                action = self.handle_menu_back_click(pos)
                if action == 'back':
                    self.back_to_main_menu()
                elif self.show_main_menu:
                    # handle main menu buttons
                    action = self.handle_main_menu_click(pos)
                    if action:
                        self.handle_menu_action(action)
                elif self.show_howto:
                    # handle how-to buttons
                    action = self.handle_howto_click(pos)
                    if action == 'back':
                        self.back_to_main_menu()
                else:
                    # handle game buttons
                    action = self.handle_option_click(pos)
                    if action:
                        self.handle_option_action(action)