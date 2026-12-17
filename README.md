# Driver Drowsiness Detection System

## About the Project
The Driver Drowsiness Detection System is a Python-based computer vision project that monitors a driver's eyes through a webcam and detects signs of drowsiness.

When the system detects that the driver's eyes remain closed for a certain period, it displays a warning and activates an alarm to alert the driver.

## Features
- Real-time face detection using Dlib.
- Facial landmark detection.
- Eye Aspect Ratio (EAR) calculation.
- Drowsiness detection based on eye closure.
- Audio alarm using Pygame.

## Technologies Used
- Python
- OpenCV
- Dlib
- Pygame
- SciPy
- imutils

## Project Structure
```text
driver_drowsiness_detection/
├── assets/
│   └── alarm.mp3
├── models/
│   └── shape_predictor_68_face_landmarks.dat
├── drowsiness_detector.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project folder:
   ```bash
   cd driver_drowsiness_detection
   ```

3. Create and activate a virtual environment:
   ```bash
   py -3.11 -m venv venv
   ```

   Windows:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

5. Download the required facial landmark model and place it inside the `models/` folder.

6. Add the alarm audio file inside the `assets/` folder.

7. Run the application:
   ```bash
   python drowsiness_detector.py
   ```

## How It Works

1. The webcam captures the driver's face.
2. Dlib detects facial landmarks.
3. The system calculates the Eye Aspect Ratio (EAR).
4. If the EAR remains below a predefined threshold for a specified number of frames, drowsiness is detected.
5. A warning and audio alarm alert the driver.

## Future Improvements
- Head movement detection.
- Improved detection under different lighting conditions.
- Integration with a mobile or vehicle-based system.
- More robust detection using machine learning.

## Note
This project is an educational prototype and should not be used as a replacement for certified driver safety systems.
