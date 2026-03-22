import cv2
from utils import draw_text_with_bg

class UIOverlay:
    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.color_primary = (255, 255, 255)
        self.color_accent = (0, 255, 0)
        self.color_warning = (0, 0, 255)

    def draw_scores(self, img, player_score, computer_score):
        # Drawn a little lower to not overlap with state text
        draw_text_with_bg(img, f"Player: {player_score}", (10, 80), self.font, 0.8, self.color_primary, 2)
        draw_text_with_bg(img, f"Computer: {computer_score}", (400, 80), self.font, 0.8, self.color_primary, 2)

    def draw_state(self, img, state_text):
        # Draw current state centered top
        (w, h), _ = cv2.getTextSize(state_text, self.font, 1, 2)
        x = int((img.shape[1] - w) / 2)
        draw_text_with_bg(img, state_text, (x, 40), self.font, 1, self.color_accent, 2)

    def draw_moves(self, img, player_move, computer_move):
        draw_text_with_bg(img, f"You: {player_move}", (10, 100), self.font, 1, self.color_accent, 2)
        draw_text_with_bg(img, f"CPU: {computer_move}", (350, 100), self.font, 1, self.color_warning, 2)

    def draw_result(self, img, winner_text):
        if winner_text == "Draw":
            color = (0, 255, 255)
        elif winner_text == "Player":
            color = self.color_accent
        elif winner_text == "Try Again":
            color = self.color_warning
        else:
            color = self.color_warning

        text = f"Winner: {winner_text}" if winner_text not in ["Try Again"] else winner_text
        (w, h), _ = cv2.getTextSize(text, self.font, 1.2, 3)
        x = int((img.shape[1] - w) / 2)
        draw_text_with_bg(img, text, (x, 150), self.font, 1.2, color, 3)

    def draw_countdown(self, img, time_left):
        text = str(time_left)
        (w, h), _ = cv2.getTextSize(text, self.font, 5, 10)
        x = int((img.shape[1] - w) / 2)
        y = int((img.shape[0] + h) / 2)
        cv2.putText(img, text, (x, y), self.font, 5, self.color_warning, 10)

    def draw_instructions(self, img):
        draw_text_with_bg(img, "Press 's' to Start", (10, 460), self.font, 0.7, self.color_primary, 2)
        draw_text_with_bg(img, "Press 'q' to Quit", (430, 460), self.font, 0.7, self.color_primary, 2)
