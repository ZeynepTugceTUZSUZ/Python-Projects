import cv2 as cv
import numpy as np

img = cv.imread('../../Photos/cat.jpg')
cv.imshow('cat',img)

'''
[1,0,x]⟹x′=1*x+0*y+x=x+x_translation   -/+ => left/right
[0,1,y]⟹y'=0*x+1*y+y=y+y_translation
[a b; c d] → lineer dönüşüm
a→ x’in x eksenine etkisi
b → y’nin x eksenine etkisi
c → x’in y eksenine etkisi
d → y’nin y eksenine etkisi
[t_x, t_y] → translation (taşıma)
'''
def translate(img,x,y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

translated = translate(img,10,10)
cv.imshow('translated',translated)

def rotate(img,angle,rotPoint=None):
    (height,width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2,height//2)

    rotMat = cv.getRotationMatrix2D(rotPoint,angle,1.0)
    dimensions = (width,height)

    return cv.warpAffine(img,rotMat,dimensions)

rotated = rotate (img,45)
cv.imshow('rotated',rotated)

double_rotated = rotate(rotated,45)
cv.imshow('double_rotated',double_rotated)

flip = cv.flip(img,0)
cv.imshow('flip',flip)

cv.waitKey(0)