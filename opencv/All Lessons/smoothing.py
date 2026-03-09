import cv2 as cv

img = cv.imread('../../Photos/hongkong.jpg')
cv.imshow('hongkong',img)

#averaging
#görselin kenarlarındaki piksellerin netliğinin ortalaması
average = cv.blur(img,(3,3))
cv.imshow('average',average)

#gaussian blur
gauss = cv.GaussianBlur(img,(3,3),0)
cv.imshow('gauss',gauss)

#median blur
median = cv.medianBlur(img,3)
cv.imshow('median',median)

#bilateral
bilateral = cv.bilateralFilter(img,10,35,25)
cv.imshow('bilateral',bilateral)
cv.waitKey(0)