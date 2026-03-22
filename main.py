import cv2
import time
from hand_tracking import HandTracker
from gesture import GestureRecognizer
from game_logic import GameLogic
from ui import UIOverlay


def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    tracker = HandTracker(detection_con=0.8)
    recognizer = GestureRecognizer()
    logic = GameLogic()
    ui = UIOverlay()

    state = "IDLE"  # IDLE, COUNTDOWN, RESULT, INVALID
    countdown_start_time = 0
    countdown_duration = 3
    result_start_time = 0
    result_duration = 3
    invalid_start_time = 0
    invalid_duration = 2

    player_move_final = "None"
    computer_move_final = "None"
    winner = "None"

    while True:
        success, img = cap.read()
        if not success:
            print("Failed to capture image. Exiting...")
            break

        img = cv2.flip(img, 1) # horizontal flip
        img = tracker.find_hands(img, draw=True)
        lm_list, handedness = tracker.find_position(img, draw=False)

        current_gesture = "None"
        if len(lm_list) != 0:
            fingers = recognizer.fingers_up(lm_list, handedness)
            current_gesture = recognizer.get_gesture(fingers)

        ui.draw_scores(img, logic.player_score, logic.computer_score)

        if state == "IDLE":
            ui.draw_state(img, "Ready?")
            ui.draw_instructions(img)

        elif state == "COUNTDOWN":
            elapsed_time = time.time() - countdown_start_time
            time_left = int(countdown_duration - elapsed_time) + 1

            if elapsed_time >= countdown_duration:
                player_move_final = current_gesture
                if player_move_final in ["Rock", "Paper", "Scissors"]:
                    computer_move_final = logic.get_computer_move()
                    winner = logic.determine_winner(player_move_final, computer_move_final)
                    state = "RESULT"
                    result_start_time = time.time()
                else:
                    state = "INVALID" # Retry on invalid grab
                    invalid_start_time = time.time()
            else:
                ui.draw_countdown(img, time_left)
                cv2.putText(img, f"Current: {current_gesture}", (10, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        elif state == "RESULT":
            ui.draw_state(img, "Game Over")
            ui.draw_moves(img, player_move_final, computer_move_final)
            ui.draw_result(img, winner)

            if time.time() - result_start_time > result_duration:
                state = "IDLE"

        elif state == "INVALID":
            ui.draw_state(img, "Invalid Gesture")
            ui.draw_result(img, "Try Again")

            if time.time() - invalid_start_time > invalid_duration:
                state = "IDLE"

        cv2.imshow("Rock Paper Scissors", img)

        key = cv2.waitKey(1)
        if key == ord('q') or key == 27:
            break
        elif key == ord('s') and state == "IDLE":
            state = "COUNTDOWN"
            countdown_start_time = time.time()

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
