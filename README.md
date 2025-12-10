# Biometric Face Authentication System
A simple Python-based face enrollment and authentication system built using:

- OpenCV for webcam capture
- face_recognition (dlib) for face detection and embeddings
- A custom FaceStore data structure (hash table with linked list chaining) to store face embeddings in memory

This project demonstrates the fundamentals of biometric authentication using facial embeddings.

## Features
1. User Enrollment
- Captures multiple face samples from the webcam
- Extracts facial embeddings using face_recognition
- Stores embeddings inside a custom hash table structure
- Each user can have multiple embeddings stored for better matching accuracy

2. User Authentication
- Captures a face from the webcam
- Computes its embedding
- Compares it to all stored embeddings using Euclidean distance
- Accepts or denies access based on a configurable threshold

3. Custom Data Structure (FaceStore)
- Uses a hash table with linked-list chaining
- Each bucket contains nodes storing:
  - username
  - list of embeddings
- Supports:
  - insert()
  - get_embeddings()
  - find_best_match()

## Project Structure
.
├── main.py         # Main application with enrollment and authentication menu
├── face_store.py   # Custom data structure for storing and searching embeddings
└── README.md       # Project documentation

## How It Works
Enrollment Flow:
1. Start webcam
2. Detect a face
3. Extract embedding
4. Store in hash table under that username
5. Repeat until required number of samples is collected

Authentication Flow:
1. Capture face from webcam
2. Extract embedding
3. Compare with all stored embeddings
4. Find minimum Euclidean distance
5. If distance < threshold then Access Granted
6. Otherwise Access Denied

## Libraries Used
- opencv-python
- face_recognition
- numpy

## Usage
Run the program:

    python main.py

Menu options:

    1. Enroll new user
    2. Authenticate user
    3. Exit

## Important Notes
- All enrolled embeddings are stored in memory only (not saved to disk).
- This implementation is intended for educational and demonstration purposes, not production security.
- The threshold value directly affects accuracy (lower values make matching stricter).

## Future Improvements
- Save and load enrollment data using files
- Add GUI (Tkinter or PyQt)
- Add liveness detection for anti-spoofing
- Use stronger embedding models such as InsightFace or ArcFace
