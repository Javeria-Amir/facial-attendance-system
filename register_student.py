import cv2
import os

# ── Change this to the student's name ──
student_name = "Javeria"

# Create folder for this student
save_path = f"known_faces/{student_name}"
os.makedirs(save_path, exist_ok=True)

# Open webcam
cam = cv2.VideoCapture(0)
count = 0

print(f"📸 Capturing photos for: {student_name}")
print("Press S to save a photo | Press Q to quit")

while True:
    ret, frame = cam.read()
    if not ret:
        print("Camera not found!")
        break

    # Show live feed
    cv2.imshow(f"Registering: {student_name}", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        count += 1
        filename = f"{save_path}/{student_name}_{count}.jpg"
        cv2.imwrite(filename, frame)
        print(f"✅ Saved: {filename}")

    elif key == ord('q'):
        print(f"Done! {count} photos saved for {student_name}")
        break

cam.release()
cv2.destroyAllWindows()