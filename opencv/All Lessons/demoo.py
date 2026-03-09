import cv2

# Resmi oku
img = cv2.imread("../../Photos/resim.jpg")

def rescaleFrame(frame,scale=2):
    width = int (frame.shape[1]*scale)
    height = int(frame.shape[0]*scale)
    dimensions = (width,height)
    return cv2.resize(frame,dimensions,interpolation=cv2.INTER_AREA)
# Eğer resim yoksa hata vermesin
if img is None:
    print("Resim bulunamadı!")
else:
    # Görüntüyü göster
    img_resized = rescaleFrame(img,2)
    cv2.imshow("Görüntü", img_resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

