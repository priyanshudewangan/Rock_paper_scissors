class GestureRecognizer:
    def __init__(self):
        # Tip ids for thumb, index, middle, ring, pinky
        self.tip_ids = [4, 8, 12, 16, 20]

    def fingers_up(self, lm_list, handedness="Right"):
        if len(lm_list) == 0:
            return []

        fingers = []

        # Thumb
        # MediaPipe handedness is flipped when the camera is mirrored.
        # Since main.py uses cv2.flip(img, 1), we must invert the checking logic.
        # The x-coordinates from MediaPipe are calculated AFTER the flip.
        # If it says Right, it's actually the user's Left hand.
        # For user's Left hand (identified as Right), thumb is UP if tip.x > joint.x
        # For user's Right hand (identified as Left), thumb is UP if tip.x < joint.x
        if handedness == "Right": # Actually Left Hand
            if lm_list[self.tip_ids[0]][1] > lm_list[self.tip_ids[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
        else: # Left hand (Actually Right Hand)
            if lm_list[self.tip_ids[0]][1] < lm_list[self.tip_ids[0] - 1][1]:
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
        # Scissors: Index and Middle up, Thumb and others down
        if fingers == [0, 1, 1, 0, 0]:
            return "Scissors"

        return "None"
