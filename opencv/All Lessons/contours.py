import cv2
import cv2 as cv
import numpy as np
img = cv.imread('../../Photos/cat.jpg')
cv.imshow('cat',img)

blank = np.zeros(img.shape,dtype='uint8')
cv.imshow('blank',blank)

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv2.imshow('gray',gray)

blur = cv.GaussianBlur(img,(5,5),cv.BORDER_DEFAULT)
cv.imshow('blur',blur)

canny = cv.Canny(blur,50,125)
cv.imshow('canny',canny)

ret, thresh = cv.threshold(gray,125,255,cv.THRESH_BINARY)
cv.imshow('thresh',thresh)

contours, hierarchies = cv.findContours(thresh,cv.RETR_LIST,cv.CHAIN_APPROX_NONE)
print(f'{len(contours)} contour(s) found!')

cv.drawContours(blank,contours,-1,(0,0,255),1)
cv.imshow('contours_drawn',blank)
cv.waitKey(0)