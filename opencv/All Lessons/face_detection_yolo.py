from ultralytics import YOLO
import cv2

# model yükle
model = YOLO("../Requirements/yolov8n.pt")

# görüntü oku
img = cv2.imread("../../Photos/family.jpg")

# detection
results = model(img)

# sonucu çiz
annotated = results[0].plot()

# göster
cv2.imshow("YOLO Detection", annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()