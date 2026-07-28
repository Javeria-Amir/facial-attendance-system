# Facial Attendance System

An individual project that automates attendance tracking using real-time facial recognition.
<img width="1092" height="677" alt="image" src="https://github.com/user-attachments/assets/e250529d-e3e9-4642-a4d8-b1d968f82884" />

---

## Objective
To eliminate manual attendance tracking by building a real-time facial recognition system that automatically detects and identifies registered students through a webcam, logs their attendance with timestamps, and displays live results on a GUI dashboard.

---

## Features
- Real-time face detection and recognition via webcam
- Accurate face encoding and matching pipeline built with dlib, supporting multiple individuals
- Automated attendance logging — records student name, date, and time into a structured CSV file
- Live GUI dashboard showing present student count and attendance sidebar
- Modular codebase with separate components for registration, encoding, and recognition

---

## Tech Stack
- Python 3.11
- OpenCV
- face_recognition
- dlib
- NumPy
- Pandas
- Pillow
- tkinter

---

## Project Structure
- `register_student.py` — captures and registers new student face images
- `encode_faces.py` — generates face encodings from registered images
- `recognize.py` — runs real-time recognition via webcam and logs attendance
- `known_faces/` — dataset of registered student images (excluded from repo for privacy)
- `encodings.pkl` — trained face encodings database (generated after running encode_faces.py)
- `attendance.csv` — auto-generated attendance log
- `requirements.txt` — required Python libraries

---

## Installation Steps

### 1. Clone this repository
```bash
git clone https://github.com/Javeria-Amir/facial-attendance-system.git
cd facial-attendance-system
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dlib (Windows)
Download the pre-built wheel for Python 3.11 from:
https://github.com/z-mahmud22/Dlib_Windows_Python3.x

Then install:
```bash
pip install path/to/dlib-19.24.1-cp311-cp311-win_amd64.whl
```

### 4. Install remaining dependencies
```bash
pip install -r requirements.txt
```

---

## Required Libraries
- opencv-python==4.13.0.92
- face-recognition==1.3.0
- dlib==19.24.1
- numpy==1.26.4
- pandas==3.0.3
- pillow==12.2.0
- tkinter (built-in with Python)

---

## How to Run

### Step 1 — Register Students
Open `register_student.py` and set the student name:
```python
student_name = "YourName"
```
Run:
```bash
python register_student.py
```
Press `S` to capture photos (minimum 15), `Q` to quit.

### Step 2 — Encode Faces
```bash
python encode_faces.py
```
Processes all photos and saves encodings to `encodings.pkl`.

### Step 3 — Run the System
```bash
python recognize.py
```
Click **▶ Start** to begin real-time recognition.

---

## Expected Output
- GUI window with live webcam feed
- Green bounding box with student name when recognized
- Red bounding box for unknown faces
- Sidebar showing Student ID, Name and Time for each recognized student
- Live present student count displayed on screen
- Attendance automatically saved to `attendance.csv`

---

## Note
Face images (`known_faces/`) are excluded from this repo for privacy. Add your own images under `known_faces/<student_name>/` before running.

---

## Author
**Javeria Amir**
BS Computer Science — University of Karachi (UBIT)
Individual Project — 5th Semester
