class GestureRecognizer:
    def __init__(self):
        # Tip ids for thumb, index, middle, ring, pinky
        self.tip_ids = [4, 8, 12, 16, 20]

    def fingers_up(self, lm_list, handedness="Right"):
        if len(lm_list) == 0:
            return []
        
        fingers = []

        # Thumb
        # Thumb logic depends on handedness.
        # For Right hand: Thumb is UP if tip.x < joint.x (if palm is facing camera)
        # However, MediaPipe handedness is flipped when the camera is mirrored.
        # Given main.py uses cv2.flip(img, 1), we should consider the visual orientation.
        # To make it robust: Check if thumb tip is outside the palm horizontally.
        if handedness == "Right":
            if lm_list[self.tip_ids[0]][1] < lm_list[self.tip_ids[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
        else: # Left hand
            if lm_list[self.tip_ids[0]][1] > lm_list[self.tip_ids[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        # 4 fingers (Index, Middle, Ring, Pinky)
        for id in range(1, 5):
            if lm_list[self.tip_ids[id]][2] < lm_list[self.tip_ids[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    def get_gesture(self, fingers):
        if not fingers or len(fingers) != 5:
            return "None"

        # Rock: All fingers down
        if fingers == [0, 0, 0, 0, 0]:
            return "Rock"
        # Paper: All fingers up
        if fingers == [1, 1, 1, 1, 1]:
            return "Paper"
        # Scissors: Index and Middle up
        if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            return "Scissors"
            
        return "None"
