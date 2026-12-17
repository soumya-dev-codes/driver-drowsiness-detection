import os
import cv2
import dlib
import pygame
from scipy.spatial import distance as dist
from imutils import face_utils

# 2 loading the audio alarm
# Initialize Pygame mixer for the alarm sound
# Initialize Pygame mixer for the alarm sound
import os

pygame.mixer.init()

# Get the current project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load alarm sound from assets folder
alarm_path = os.path.join(
    BASE_DIR,
    "assets",
    "freesound_community-alarm-clock-short-6402.mp3"
)

pygame.mixer.music.load(alarm_path)
#2,math function every eye is represented by 6 dots
def compute_ear(eye):
    # Compute the vertical distances
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    # Compute the horizontal distance
    C = dist.euclidean(eye[0], eye[3])
    # Compute the Eye Aspect Ratio
    ear = (A + B) / (2.0 * C)
    return ear

#3 Thresholds and frame counters
EAR_THRESHOLD = 0.25  # Lower than this means eye is closed
CONSECUTIVE_FRAMES = 20  # Number of frames the eye must stay closed to trigger alarm
COUNTER = 0
        
#4 loading ai face trackers
#  Initialize Dlib's face detector and landmark predictor
# 4. Loading AI face trackers
# Initialize Dlib's face detector and landmark predictor

detector = dlib.get_frontal_face_detector()

# Load facial landmark predictor from models folder
model_path = os.path.join(
    BASE_DIR,
    "models",
    "shape_predictor_68_face_landmarks.dat"
)

predictor = dlib.shape_predictor(model_path)

# Grab the indexes of the facial landmarks for the left and right eye
(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

# 5 continuous video loop
# Start the video stream
cap = cv2.VideoCapture(0) #turns on webcam

while True:
    ret, frame = cap.read()
    if not ret:
        break
        
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = detector(gray, 0)
#6 Eye isolation and EAR averaging.
    for rect in rects:
        shape = predictor(gray, rect)
        shape = face_utils.shape_to_np(shape)

        #Extract eye coordinates and compute EAR
        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]
        leftEAR = compute_ear(leftEye)
        rightEAR = compute_ear(rightEye)

        # Average the EAR for both eyes
        ear = (leftEAR + rightEAR) / 2.0

        #7 Visualizing the eyes(outlines your eyes) Optional: Visualize the eye contours
        leftEyeHull = cv2.convexHull(leftEye)
        rightEyeHull = cv2.convexHull(rightEye)
        cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)

        # Check if EAR is below the threshold
        #9.Alaram logic engines
        if ear < EAR_THRESHOLD:
            COUNTER += 1
            if COUNTER >= CONSECUTIVE_FRAMES:
                cv2.putText(frame, "DROWSINESS ALERT!", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                if not pygame.mixer.music.get_busy():
                    pygame.mixer.music.play()
        else:
            COUNTER = 0
            pygame.mixer.music.stop()
#10. EAR score display
        cv2.putText(frame, f"EAR: {ear:.2f}", (300, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    cv2.imshow("Drowsiness Detector", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()