import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('../../Photos/hongkong.jpg')
cv.imshow('hongkong',img)

blank = np.zeros(img.shape[:2],'uint8')

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

circle = cv.circle(blank,(img.shape[1]//2,img.shape[0]//2),100,255,-1)
cv.imshow('Circle',circle)

mask = cv.bitwise_and(gray,gray,mask=circle)
cv.imshow('Mask',mask)

colour_mask = cv.bitwise_and(img,img,mask = circle)
cv.imshow('colour_mask',colour_mask)

gray_hist = cv.calcHist([gray],[0],mask,[256],[0,256])

plt.figure()
plt.title('Grayscale Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()

#Color Histogram
plt.figure()
plt.title('Colorscale Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
colors = ('b','g','r')
for i,col in enumerate(colors):
    hist = cv.calcHist([img],[i],circle,[256],[0,256])
    plt.plot(hist,color=col)
    plt.xlim([0,256])

plt.show()
cv.waitKey(0)
cv.destroyAllWindows()