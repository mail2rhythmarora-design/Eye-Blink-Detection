import streamlit as st
import cv2
import mediapipe as mp
import math
import time


# -----------------------------
# Streamlit
# -----------------------------

st.set_page_config(
    page_title="Eye Blink Detection",
    page_icon="👁️"
)

st.title("👁️ Eye Blink Detection using OpenCV + MediaPipe")

st.write(
    "Real-time blink detection using Eye Aspect Ratio (EAR)"
)


# -----------------------------
# MediaPipe Setup
# -----------------------------

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode


options = FaceLandmarkerOptions(

    base_options=BaseOptions(
        model_asset_path="face_landmarker.task"
    ),

    running_mode=RunningMode.VIDEO,

    num_faces=1
)


detector = FaceLandmarker.create_from_options(options)



# -----------------------------
# Eye Landmark Indexes
# -----------------------------

LEFT_EYE = [
    33, 160, 158, 133, 153, 144
]

RIGHT_EYE = [
    362, 385, 387, 263, 373, 380
]


# -----------------------------
# EAR Calculation
# -----------------------------

def distance(p1, p2):

    return math.sqrt(
        (p1.x-p2.x)**2 +
        (p1.y-p2.y)**2
    )


def calculate_ear(landmarks, eye):

    p1 = landmarks[eye[0]]
    p2 = landmarks[eye[1]]
    p3 = landmarks[eye[2]]
    p4 = landmarks[eye[3]]
    p5 = landmarks[eye[4]]
    p6 = landmarks[eye[5]]


    vertical = (
        distance(p2,p6)
        +
        distance(p3,p5)
    )


    horizontal = distance(
        p1,p4
    )


    ear = vertical/(2*horizontal)

    return ear



# -----------------------------
# Camera
# -----------------------------

start = st.button("▶ Start Camera")

frame_placeholder = st.empty()


blink_count = 0
closed_frames = 0


EAR_THRESHOLD = 0.20



if start:

    cap = cv2.VideoCapture(0)

    timestamp = 0


    while True:

        ret, frame = cap.read()

        if not ret:
            break


        frame = cv2.flip(frame,1)


        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )


        result = detector.detect_for_video(
            mp_image,
            timestamp
        )


        timestamp += 1



        if result.face_landmarks:


            landmarks = result.face_landmarks[0]


            left_ear = calculate_ear(
                landmarks,
                LEFT_EYE
            )


            right_ear = calculate_ear(
                landmarks,
                RIGHT_EYE
            )


            ear = (
                left_ear +
                right_ear
            ) / 2



            if ear < EAR_THRESHOLD:

                closed_frames += 1


            else:

                if closed_frames >= 2:

                    blink_count += 1


                closed_frames = 0



            cv2.putText(
                frame,
                f"Blinks: {blink_count}",
                (30,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )


            cv2.putText(
                frame,
                f"EAR: {ear:.2f}",
                (30,90),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,0,0),
                2
            )



        frame_placeholder.image(
            cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )
        )


        time.sleep(0.03)


    cap.release()