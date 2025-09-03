import face_recognition
import cv2

# Load gambar
image = face_recognition.load_image_file("test_image.jpg")

# Deteksi lokasi wajah (face_locations)
face_locations = face_recognition.face_locations(image)

print(f"Ditemukan {len(face_locations)} wajah.")

# Convert ke BGR untuk OpenCV tampilkan
image_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

# Gambar kotak wajah
for (top, right, bottom, left) in face_locations:
    # Gambar kotak warna biru tebal 3 px
    cv2.rectangle(image_bgr, (left, top), (right, bottom), (255, 0, 0), 3)

# Tampilkan gambar dengan kotak wajah
cv2.imshow("Detected Faces", image_bgr)
cv2.waitKey(0)
cv2.destroyAllWindows()
