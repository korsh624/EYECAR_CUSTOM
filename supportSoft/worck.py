import cv2
img=cv2.imread('we.jpg')
img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ret, img = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY)
imgcopy=img.copy()
imgcopy=cv2.resize(imgcopy,(960,1280))
cv2.imshow('img',imgcopy)
cv2.waitKey(0)