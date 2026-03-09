import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3),dtype = 'uint8')
blank[200:300,300:400] = 0,0,255
cv.imshow('Green',blank)

cv.rectangle(blank,(0,0),(250,250),(0,255,0),thickness=-1)#thickness = cv.FILLED = -1
cv.imshow('rectangle',blank)

cv.circle(blank,(blank.shape[0]//2,blank.shape[1]//2),70,(255,0,0),thickness=10)
cv.imshow('circle',blank)

cv.line(blank,(50,50),(150,150),(255,0,255),thickness=2)
cv.imshow('line',blank)

cv.putText(blank,'hello',(255,255),cv.FONT_HERSHEY_SIMPLEX,1.0,(255,255,255),2)
cv.imshow('text',blank)
cv.waitKey(0)