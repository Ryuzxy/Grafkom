import pygame
import json
import random
import time
from config import OBJECTS, SHAPE_COLORS, QUESTION_TIME

class PuzzleQuestion:
    def __init__(self, target_shape, target_color, correct_object, options):
        self.target_shape = target_shape 
        self.target_color = target_color  # RGB tuple
        self.correct_object = correct_object
        self.options = options  # List of object names
        self.selected_answer = None
        self.start_time = time.time()
        self.time_limit = QUESTION_TIME
    
    @property
    def time_remaining(self):
        return max(0, self.time_limit - (time.time() - self.start_time))
    
    @property
    def is_timed_out(self):
        return self.time_remaining <= 0
    
    def check_answer(self, selected_object):
        self.selected_answer = selected_object
        return selected_object == self.correct_object

class GameLogic:
    def __init__(self):
        self.score = 0
        self.current_question = None
        self.feedback = ""
        self.feedback_timer = 0
        self.correct_streak = 0
        self.questions_answered = 0
        self.load_questions()
        self.generate_new_question()
    
    def load_questions(self):
        """Load questions from JSON or generate default ones"""
        # For now, generate default questions
        self.available_objects = list(OBJECTS.keys())
    
    def generate_new_question(self):
        """Generate a new random question"""
        # Random target shape and color
        target_shape = random.choice(['circle', 'square', 'triangle', 'rectangle', 'star', 'heart', 'hexagon'])
        target_color = random.choice(SHAPE_COLORS)
        
        # Find correct object for this shape
        correct_object = random.choice([obj for obj, shape in OBJECTS.items() if shape == target_shape])
        
        # Generate wrong options (different shape)
        wrong_objects = [obj for obj in self.available_objects if obj != correct_object]
        wrong_options = random.sample(wrong_objects, min(3, len(wrong_objects)))
        
        # Combine options and shuffle
        options = [correct_object] + wrong_options
        random.shuffle(options)
        
        self.current_question = PuzzleQuestion(target_shape, target_color, correct_object, options)
        self.feedback = ""

    def reset(self):
        """Reset core game state (score, streak, questions, feedback)."""
        self.score = 0
        self.feedback = ""
        self.feedback_timer = 0
        self.correct_streak = 0
        self.questions_answered = 0
        self.current_question = None

    def start_new_game(self):
        """Convenience to reset and start."""
        self.reset()
        self.generate_new_question()
    
    def handle_answer(self, selected_object):
        """Handle player's answer and return if correct"""
        if self.current_question and not self.current_question.is_timed_out:
            is_correct = self.current_question.check_answer(selected_object)
            self.questions_answered += 1
            
            if is_correct:
                self.score += 100
                self.correct_streak += 1
                bonus = (self.correct_streak - 1) * 50  # Bonus for streaks
                if bonus > 0:
                    self.score += bonus
                    self.feedback = f"Hebat! Benar! +{100 + bonus} points"
                else:
                    self.feedback = "Benar! +100 points"
            else:
                self.correct_streak = 0
                correct_shape = OBJECTS[self.current_question.correct_object]
                shape_names = {'circle': 'lingkaran', 'square': 'persegi', 'triangle': 'segitiga', 'rectangle': 'persegi panjang', 'star': 'bintang', 'heart': 'hati', 'hexagon': 'segienam'}
                self.feedback = f"Coba lagi! Bentuknya {shape_names[correct_shape]}, lho!"
            
            self.feedback_timer = 3.0  # Show feedback for 3 seconds
            return is_correct
        
        return False
    
    def update(self, dt):
        """Update game state"""
        if self.feedback_timer > 0:
            self.feedback_timer -= dt
        
        # Auto-generate new question if current one is answered or timed out
        if (self.current_question and 
            (self.current_question.selected_answer or self.current_question.is_timed_out) and
            self.feedback_timer <= 0):
            if self.current_question.is_timed_out and not self.current_question.selected_answer:
                self.feedback = "Waktu habis! Yuk coba lagi!"
                self.correct_streak = 0
                self.feedback_timer = 2.0
            self.generate_new_question()