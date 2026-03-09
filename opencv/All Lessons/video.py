import cv2

cap = cv2.VideoCapture('../../Photos/seçmelivlog_naz.mp4')

def rescaleFrame(frame,scale = 0.5):
    width = int(frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)
    dimensions = (width,height)
    return cv2.resize(frame,dimensions,interpolation=cv2.INTER_AREA)

if not cap.isOpened():
    print("Kamera açılamadı!")
else:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Frame alınamadı!")
            break
        resize_video = rescaleFrame(frame,0.5)
        cv2.imshow("seçmelivlog_naz", frame)
        cv2.imshow("resize_video",resize_video)

        # 'q' tuşuna basınca çık
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Kaynakları kapat
cap.release()
cv2.destroyAllWindows()