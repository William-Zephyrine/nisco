import cv2
import numpy as np

def remove(img):
    image = cv2.imread(img)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lg = np.array([100,50,50])
    ug = np.array([130,255,255])
    mask = cv2.inRange(hsv,lg,ug)
    mskinv = cv2.bitwise_not(mask)
    fore = cv2.bitwise_and(image,image, mask=mskinv)
    cv2.imshow('foreground',fore)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

remove('gambar.jpg') 
