import cv2 as cv

img = cv.imread('../../Photos/insan.jpg')
cv.imshow('insan',img)

img2 = cv.imread('../../Photos/family.jpg')
cv.imshow('family',img2)

gray = cv.cvtColor(img2,cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

haar_cascade = cv.CascadeClassifier('../Requirements/haar_face.xml')
faces_rect = haar_cascade.detectMultiScale(gray,scaleFactor=1.05,minNeighbors=5)
print(f'Number of faces found={len(faces_rect)}')

for ( x,y,w,h) in faces_rect:
    cv.rectangle(img2,(x,y),(x+w,y+h),(0,255,0),thickness=2)

cv.imshow('detected faces',img2)
cv.waitKey(0)