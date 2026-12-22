# Eye-Blink-Detection
Real-time eye blink detection using Python and OpenCV.
# 👁️ Eye Blink Detection Using Python and OpenCV

## Project Overview

This project detects eye blinks using computer vision techniques and Python. It uses facial landmark information to monitor eye movements and identify when a person blinks.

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
├── Eye_Blink_Detection.py
├── Eye_Blink_Detection.ipynb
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
python Eye_Blink_Detection.py
```

## Applications

- Driver drowsiness monitoring.
- Human-computer interaction.
- Eye movement analysis.
- Computer vision applications.

## Author

BCA Student | Python and Computer Vision Enthusiast
