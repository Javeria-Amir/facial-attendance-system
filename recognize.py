import face_recognition
import cv2
import pickle
import numpy as np
from datetime import datetime
import pandas as pd
import os
import tkinter as tk
from PIL import Image, ImageTk
import threading

# ── Load known encodings ──
with open("encodings.pkl", "rb") as f:
    data = pickle.load(f)

known_encodings = data["encodings"]
known_names = data["names"]

# ── Attendance tracking ──
attendance = {}
student_id_map = {}
csv_file = "attendance.csv"

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
else:
    df = pd.DataFrame(columns=["ID", "Name", "Date", "Time", "Status"])

def mark_attendance(name):
    global df
    if name not in attendance:
        student_num = len(attendance) + 1
        student_id = f"STU-{str(student_num).zfill(3)}"
        attendance[name] = student_id
        now = datetime.now()
        new_row = pd.DataFrame([{
            "ID": student_id,
            "Name": name,
            "Date": now.strftime("%Y-%m-%d"),
            "Time": now.strftime("%H:%M:%S"),
            "Status": "Present"
        }])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(csv_file, index=False)
        update_sidebar(student_id, name, now.strftime("%H:%M:%S"))
        update_count()

def update_count():
    count_label.config(text=f"Total Present: {len(attendance)}")

def update_sidebar(student_id, name, time):
    # Add row to sidebar
    row = len(attendance)
    bg = "#2e2e3e" if row % 2 == 0 else "#3a3a4e"

    tk.Label(sidebar_list, text=str(len(attendance)), font=("Courier", 10),
             bg=bg, fg="#00ff99", width=4).grid(row=row, column=0, sticky="ew", padx=1, pady=1)
    tk.Label(sidebar_list, text=student_id, font=("Courier", 10),
             bg=bg, fg="white", width=9).grid(row=row, column=1, sticky="ew", padx=1, pady=1)
    tk.Label(sidebar_list, text=name, font=("Courier", 10),
             bg=bg, fg="white", width=12).grid(row=row, column=2, sticky="ew", padx=1, pady=1)
    tk.Label(sidebar_list, text=time, font=("Courier", 10),
             bg=bg, fg="#aaaaaa", width=10).grid(row=row, column=3, sticky="ew", padx=1, pady=1)

def start_recognition():
    global running, cam
    running = True
    cam = cv2.VideoCapture(0)
    start_btn.config(state=tk.DISABLED)
    stop_btn.config(state=tk.NORMAL)
    threading.Thread(target=recognition_loop, daemon=True).start()

def stop_recognition():
    global running, cam
    running = False
    if cam:
        cam.release()
    start_btn.config(state=tk.NORMAL)
    stop_btn.config(state=tk.DISABLED)
    video_label.config(image="")

def recognition_loop():
    while running:
        ret, frame = cam.read()
        if not ret:
            break

        small = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        rgb = np.ascontiguousarray(rgb, dtype=np.uint8)

        locations = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, locations)

        for (top, right, bottom, left), enc in zip(locations, encodings):
            matches = face_recognition.compare_faces(known_encodings, enc, tolerance=0.5)
            name = "Unknown"
            distances = face_recognition.face_distance(known_encodings, enc)
            best = np.argmin(distances)
            if matches[best]:
                name = known_names[best]
                mark_attendance(name)

            top *= 4; right *= 4; bottom *= 4; left *= 4
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            cv2.putText(frame, name, (left + 6, bottom - 6),
                        cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 1)

        cv2.putText(frame, f"Present: {len(attendance)}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        img = ImageTk.PhotoImage(img)
        video_label.config(image=img)
        video_label.image = img

# ── Build GUI ──
root = tk.Tk()
root.title("Facial Attendance System")
root.geometry("1100x650")
root.configure(bg="#1e1e2e")

# ── Title ──
tk.Label(root, text="Facial Attendance System", font=("Helvetica", 18, "bold"),
         bg="#1e1e2e", fg="white").pack(pady=8)

# ── Main layout ──
main_frame = tk.Frame(root, bg="#1e1e2e")
main_frame.pack(fill=tk.BOTH, expand=True, padx=10)

# ── Left: Video ──
left_frame = tk.Frame(main_frame, bg="#1e1e2e")
left_frame.pack(side=tk.LEFT, padx=10)

video_label = tk.Label(left_frame, bg="#1e1e2e")
video_label.pack()

count_label = tk.Label(left_frame, text="Total Present: 0",
                        font=("Helvetica", 13, "bold"), bg="#1e1e2e", fg="#00ff99")
count_label.pack(pady=5)

btn_frame = tk.Frame(left_frame, bg="#1e1e2e")
btn_frame.pack()

start_btn = tk.Button(btn_frame, text="▶ Start", font=("Helvetica", 11, "bold"),
                       bg="#00ff99", fg="black", padx=20, command=start_recognition)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = tk.Button(btn_frame, text="⏹ Stop", font=("Helvetica", 11, "bold"),
                      bg="#ff4f4f", fg="white", padx=20, command=stop_recognition,
                      state=tk.DISABLED)
stop_btn.grid(row=0, column=1, padx=10)

# ── Right: Sidebar ──
right_frame = tk.Frame(main_frame, bg="#2e2e3e", relief=tk.RIDGE, bd=2)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=10, pady=5)

tk.Label(right_frame, text="Attendance Record", font=("Helvetica", 12, "bold"),
         bg="#2e2e3e", fg="white").pack(pady=8)

# Sidebar header
header = tk.Frame(right_frame, bg="#1e1e2e")
header.pack(fill=tk.X, padx=5)

for col , w in [("No.", 4), ("ID", 9), ("Name", 12), ("Time", 10)]:
    tk.Label(header, text=col, font=("Courier", 10, "bold"),
             bg="#1e1e2e", fg="#00ff99", width=w).pack(side=tk.LEFT, padx=1)

# Sidebar list
sidebar_list = tk.Frame(right_frame, bg="#2e2e3e")
sidebar_list.pack(fill=tk.BOTH, padx=5, pady=5)

running = False
cam = None

root.mainloop()