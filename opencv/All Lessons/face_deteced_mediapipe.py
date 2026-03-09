import cv2 as cv
import mediapipe as mp

img = cv.imread("../../Photos/family.jpg")

rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

with mp_face_detection.FaceDetection(
        model_selection=1,
        min_detection_confidence=0.2) as face_detection:

    results = face_detection.process(rgb)

    if results.detections:
        for detection in results.detections:
            mp_drawing.draw_detection(img, detection)

cv.imshow("faces", img)
cv.waitKey(0)
cv.destroyAllWindows()