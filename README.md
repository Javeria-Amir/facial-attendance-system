# Face Recognition Attendance System

An individual project that automates attendance tracking using real-time facial recognition.

## Overview
Built a real-time facial recognition system using OpenCV and the `face_recognition` library to automatically detect and identify registered students via webcam.

## Features
- Real-time face detection and recognition via webcam
- Accurate face encoding and matching pipeline built with dlib, supporting multiple individuals with distinct face profiles
- Automated attendance logging — records student name, date, and time into a structured CSV file, eliminating manual tracking
- Modular codebase with separate components for student registration, face encoding, and real-time recognition — built for maintainability and scalability

## Tech Stack
- Python
- OpenCV
- face_recognition library
- dlib

## Project Structure
- `register_student.py` — captures and registers new student face images
- `encode_faces.py` — generates face encodings from registered images
- `recognize.py` — runs real-time recognition via webcam and logs attendance

## Setup
1. Clone this repo
git clone https://github.com/Javeria-Amir/facial-attendance-system.git

2. Install dependencies
pip install face_recognition opencv-python dlib

3. Run in order:
python register_student.py
python encode_faces.py
python recognize.py

## Note
Face images used for training (`known_faces/`) are excluded from this repo for privacy reasons. Add your own images under `known_faces/<person_name>/` before running.

## Author
Javeria Amir
