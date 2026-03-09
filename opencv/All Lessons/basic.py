import cv2
import cv2 as cv
import numpy as np

img = cv.imread('../../Photos/cat.jpg')
cv.imshow('cat',img)

pink = cv.applyColorMap(img,cv.COLORMAP_PINK)
cv.imshow('pink-cat',pink)

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('gray_cat',gray)

blur= cv.GaussianBlur(img,(25,25),cv.BORDER_DEFAULT)#ksize = odd number
cv.imshow('blur',blur)

#çizgileri gösterir
canny = cv.Canny(img,70,170)#70<kenar<175
cv.imshow('canny',canny)

#canny with blur
b_canny = cv.Canny(blur,10,50)
cv2.imshow('b_canny',b_canny)

#(5,5) veya (1,1) tuple veriyorsan OpenCV bunu kernel olarak kabul etmiyor, bu yüzden fark göremiyorsun.
#kalınlaştırma
kernel_big = np.ones((5,5), dtype='uint8')
dilated_big = cv.dilate(canny, kernel_big, iterations=1)
cv.imshow('dilated_big', dilated_big)

kernel_small = np.ones((1,1), dtype='uint8')
dilated_small = cv.dilate(canny, kernel_small, iterations=1)
cv.imshow('dilated_small', dilated_small)

#inceltme
kernel = np.ones((5,5), dtype='uint8')
eroded = cv.erode(dilated_big,kernel,iterations=1)
cv.imshow('eroded',eroded)

#resize
#| Metod               | Ne yapar                    | Ne zaman kullanılır            |
#| ------------------- | --------------------------- | ------------------------------ |
#| `cv.INTER_NEAREST`  | En yakın piksel kullanılır  | Çok hızlı ama bloklu görünür   |
#| `cv.INTER_LINEAR`   | Çevre 4 piksel ortalaması   | Küçültmede iyi, hızlı          |
#| `cv.INTER_CUBIC`    | Çevre 16 piksel ortalaması  | Büyütmede daha pürüzsüz, yavaş |
#| `cv.INTER_LANCZOS4` | Çevre 8x8 piksel ortalaması | Yüksek kaliteli büyütme        |

resize = cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow('resized',resize)

#kırpma
cropped = img[50:200,200:400]
cv.imshow('cropped',cropped)
cv.waitKey(0)