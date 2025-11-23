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
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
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
        self.game_logic.update(dt)
    
    def render(self):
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