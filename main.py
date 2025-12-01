import pygame
import sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from game_logic import GameLogic
from ui import UIManager

class ShapePuzzleGame:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("ShapeMatch - Game Edukasi Bentuk & Warna")
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.game_logic = GameLogic()
        self.ui_manager = UIManager(self.screen)

        # New menu states
        self.show_main_menu = True
        self.show_howto = False
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  
                    # If main menu visible, handle menu clicks
                    if self.show_main_menu:
                        action = self.ui_manager.handle_main_menu_click(event.pos)
                        if action == 'start':
                            self.show_main_menu = False
                        elif action == 'howto':
                            self.show_howto = True
                        elif action == 'quit':
                            self.running = False
                        continue

                    # If howto visible, handle back click
                    if self.show_howto:
                        action = self.ui_manager.handle_howto_click(event.pos)
                        if action == 'back':
                            self.show_howto = False
                        continue

                    # Check in-game "Kembali" button (menu back)
                    action = self.ui_manager.handle_menu_back_click(event.pos)
                    if action == 'back':
                        # Go back to main menu and reset game state
                        self.show_main_menu = True
                        self.ui_manager.reset_ui()
                        self.game_logic.reset()
                        self.game_logic.generate_new_question()
                        continue

                    # Normal game click handling
                    clicked_option = None
                    if self.game_logic.current_question:
                        clicked_option = self.ui_manager.check_option_click(
                            event.pos, self.game_logic.current_question
                        )
                    
                    if clicked_option and not self.game_logic.current_question.selected_answer:
                        is_correct = self.game_logic.handle_answer(clicked_option)
                        
                        # Play sound feedback
                        if is_correct:
                            self.ui_manager.play_sound('correct')
                        else:
                            self.ui_manager.play_sound('wrong')
    
    def update(self):
        dt = self.clock.get_time() / 1000.0  # Delta time in seconds
        # Pause game updates while in menus
        if not self.show_main_menu and not self.show_howto:
            self.game_logic.update(dt)
    
    def render(self):
        # If in main menu or howto, render those screens
        if self.show_main_menu:
            self.ui_manager.draw_main_menu()
        elif self.show_howto:
            self.ui_manager.draw_howto()
        else:
            self.ui_manager.draw_background()
            
            if self.game_logic.current_question:
                self.ui_manager.draw_question_area(self.game_logic.current_question)
                self.ui_manager.draw_options(self.game_logic.current_question, self.game_logic)
            
            self.ui_manager.draw_feedback(self.game_logic)
            self.ui_manager.draw_score(self.game_logic)
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = ShapePuzzleGame()
    game.run()