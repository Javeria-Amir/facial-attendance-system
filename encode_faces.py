import face_recognition
import os
import pickle
import cv2
import numpy as np

print("🔄 Starting face encoding...")

known_encodings = []
known_names = []

for student_name in os.listdir("known_faces"):
    student_folder = f"known_faces/{student_name}"
    
    if not os.path.isdir(student_folder):
        continue

    print(f"📁 Processing: {student_name}")

    for image_file in os.listdir(student_folder):
        image_path = f"{student_folder}/{image_file}"

        image = cv2.imread(image_path)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image = np.ascontiguousarray(image, dtype=np.uint8)

        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:
            known_encodings.append(encodings[0])
            known_names.append(student_name)
            print(f"  ✅ Encoded: {image_file}")
        else:
            print(f"  ⚠️ No face found in: {image_file}")

with open("encodings.pkl", "wb") as f:
    pickle.dump({"encodings": known_encodings, "names": known_names}, f)

print(f"\n🎉 Done! {len(known_encodings)} faces encoded and saved to encodings.pkl")