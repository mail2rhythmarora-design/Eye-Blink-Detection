# Eye-Blink-Detection
Real-time eye blink detection using Python and OpenCV.
# 👁️ Eye Blink Detection Using Python and OpenCV

## Project Overview

This project is a real-time Eye Blink Detection System developed using Python and OpenCV. It uses a webcam to capture live video, detects facial landmarks, and monitors eye movements to identify and count eye blinks.

The system uses the Eye Aspect Ratio (EAR) technique to determine whether the eyes are open or closed. When the EAR value falls below a predefined threshold for consecutive frames, a blink is registered.

## Technologies Used

- Python
- OpenCV
- NumPy
- Computer Vision
- Jupyter Notebook

## Working Principle

The project uses the Eye Aspect Ratio (EAR) to detect eye blinks.

When the EAR value falls below a predefined threshold, the eye is considered closed. When this condition is detected for consecutive frames, a blink is registered.

**EAR Threshold:** 0.20

## Key Features

- Real-time eye detection.
- Eye blink identification.
- Facial landmark-based analysis.
- Automatic blink counting.

## Project Structure

```text
Eye-Blink-Detection/
│
├── app.py
├── eye blink Detection.ipynb
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Python application:

```bash
python app.py
```

## Applications

- Driver drowsiness monitoring.
- Human-computer interaction.
- Eye movement analysis.
- Computer vision applications.

## Author

BCA Student | Python and Computer Vision Enthusiast
