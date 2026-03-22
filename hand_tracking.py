import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time

class HandTracker:
    def __init__(self, mode=False, max_hands=1, detection_con=0.7, track_con=0.5):
        self.mode = mode
        self.max_hands = max_hands
        self.detection_con = float(detection_con)
        self.track_con = float(track_con)

        base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=self.max_hands,
            min_hand_detection_confidence=self.detection_con,
            min_hand_presence_confidence=self.track_con,
            min_tracking_confidence=self.track_con,
            running_mode=vision.RunningMode.VIDEO)
            
        self.detector = vision.HandLandmarker.create_from_options(options)
        self.results = None

    def find_hands(self, img, draw=True):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        
        # Calculate timestamp for video mode
        # MediaPipe expects monotonically increasing timestamps in microseconds
        timestamp_ms = int(time.time() * 1000) 
        
        # Try-except block to gracefully handle any exact duplicate timestamps
        try:
            self.results = self.detector.detect_for_video(mp_image, timestamp_ms)
        except Exception as e:
            # If timestamp issues, fallback to slightly higher timestamp
            time.sleep(0.002)
            timestamp_ms = int(time.time() * 1000) 
            self.results = self.detector.detect_for_video(mp_image, timestamp_ms)

        if draw and self.results.hand_landmarks:
            for hand_landmarks in self.results.hand_landmarks:
                h, w, c = img.shape
                
                # Draw connections
                for connection in vision.HandLandmarksConnections.HAND_CONNECTIONS:
                    start_idx = connection.start
                    end_idx = connection.end
                    x1, y1 = int(hand_landmarks[start_idx].x * w), int(hand_landmarks[start_idx].y * h)
                    x2, y2 = int(hand_landmarks[end_idx].x * w), int(hand_landmarks[end_idx].y * h)
                    cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)

                # Draw points
                for lm in hand_landmarks:
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    cv2.circle(img, (cx, cy), 4, (0, 255, 0), cv2.FILLED)
                    
        return img

    def find_position(self, img, hand_no=0, draw=True):
        lm_list = []
        handedness = "Right" # default
        
        if self.results and self.results.hand_landmarks:
            if hand_no < len(self.results.hand_landmarks):
                my_hand = self.results.hand_landmarks[hand_no]
                
                # Extract handedness
                if self.results.handedness and len(self.results.handedness) > hand_no:
                    handedness_cats = self.results.handedness[hand_no]
                    if handedness_cats:
                        handedness = handedness_cats[0].category_name
                
                for id, lm in enumerate(my_hand):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
                    if draw:
                        cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
                        
        return lm_list, handedness
