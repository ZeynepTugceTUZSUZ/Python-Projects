import cv2
import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('../../Photos/hongkong.jpg')
cv.imshow('hongkong',img)

# BGR to HSV
hsv = cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv2.imshow('HSV',hsv)

#BGR to L*a*b
lab = cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow('lab',lab)

#BGR to RGB
rgb = cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow('rgb',rgb)

#HSV to BGR
hsv_bgr = cv.cvtColor(hsv,cv.COLOR_HSV2BGR)
cv.imshow('hsv_to_bgr',hsv_bgr)
cv.waitKey(0)

#plt.imshow(img)
#plt.show()