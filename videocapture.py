import cv2
import mediapipe as mp 
import time
import numpy as np


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence-0.7, min_tracking_confidence-0.7)
mp_draw = mp.solutions.drawing_utils
filters = [

None,  
'GRAYSCALE',
'SEPIA', 
'NEGATIVE',
'BLUR' 
]
current_filter = 0 

cap = cv2.VideoCapture (0)
if not cap.isOpened():
    print("Error: Could not access the webcam.")
    exit()