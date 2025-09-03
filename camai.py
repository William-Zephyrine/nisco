import cv2
import os

#Inisialisasi kamera
cap = cv2.VideoCapture(0)

#Load cascade untuk deteksi wajah 
face = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

#path aplikasi yang ingin di buka
app = ""

active = True
while active:
    #baca frame dari kamera 
    ret , frame = cap.read()

    #konversi frame ke grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #deteksi wajah
    facess = face.detectMultiScale(gray, scaleFactor=1.1,minNeighbors=5)

    if len(facess) > 0:
        os.system("notepad.exe")
        os.system("start")
        cv2.waitKey(2000)
        break
    cv2.imshow('Kamera',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()



