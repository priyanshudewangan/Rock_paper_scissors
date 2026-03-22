import random

class GameLogic:
    def __init__(self):
        self.random = random
        self.choices = ["Rock", "Paper", "Scissors"]
        self.player_score = 0
        self.computer_score = 0
        
    def get_computer_move(self):
        return self.random.choice(self.choices)
        
    def determine_winner(self, player_move, computer_move):
        if player_move == computer_move:
            return "Draw"
            
        if player_move == "Rock":
            if computer_move == "Scissors":
                self.player_score += 1
                return "Player"
            else:
                self.computer_score += 1
                return "Computer"
                
        elif player_move == "Paper":
            if computer_move == "Rock":
                self.player_score += 1
                return "Player"
            else:
                self.computer_score += 1
                return "Computer"
                
        elif player_move == "Scissors":
            if computer_move == "Paper":
                self.player_score += 1
                return "Player"
            else:
                self.computer_score += 1
                return "Computer"
                
        return "None"
