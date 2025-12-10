# main.py
import cv2
import face_recognition

from face_store import FaceStore

store = FaceStore()


# ENROLLMENT FUNCTION
# -------------------
def enroll_user(username, num_images=3):
    cap = cv2.VideoCapture(0)
    count = 0
    print(f"[INFO] Enrolling user '{username}' — capture {num_images} samples.")

    while count < num_images:
        ret, frame = cap.read()
        if not ret:
            continue

        # Detect faces
        faces = face_recognition.face_locations(frame)
        # Draw rectangles
        for (top, right, bottom, left) in faces:
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

        cv2.imshow("Enrollment - Press SPACE to capture", frame)
        key = cv2.waitKey(1)

        if key == 32:  # SPACE key
            if faces:
                embedding = face_recognition.face_encodings(frame, faces)[0]
                store.insert(username, embedding)
                count += 1
                print(f"Captured sample {count}/{num_images}")
            else:
                print("No face detected. Try again.")

        elif key == 27:  # ESC key to cancel
            print("Enrollment cancelled.")
            break

    cap.release()
    cv2.destroyAllWindows()
    if count == num_images:
        print(f"[INFO] Enrollment completed for '{username}'.")


# -------------------
# AUTHENTICATION FUNCTION
# -------------------
def authenticate(threshold=0.45):
    cap = cv2.VideoCapture(0)
    print("[INFO] Authenticating user — press ESC to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        faces = face_recognition.face_locations(frame)
        for (top, right, bottom, left) in faces:
            cv2.rectangle(frame, (left, top), (right, bottom), (255, 0, 0), 2)

        cv2.imshow("Authentication - Press SPACE to verify", frame)
        key = cv2.waitKey(1)

        if key == 32:  # SPACE key to capture
            if faces:
                query_emb = face_recognition.face_encodings(frame, faces)[0]
                user, dist = store.find_best_match(query_emb, threshold)
                if user:
                    print(f"✅ Access Granted — Welcome, {user} (distance={dist:.3f})")
                else:
                    print(f"❌ Access Denied (best distance={dist:.3f})")
            else:
                print("No face detected. Try again.")
            break
        elif key == 27:  # ESC key to exit
            print("Authentication cancelled.")
            break

    cap.release()
    cv2.destroyAllWindows()


# -------------------
# MAIN MENU
# -------------------
if __name__ == "__main__":
    while True:
        print("\n--- FACE AUTHENTICATION SYSTEM ---")
        print("1. Enroll new user")
        print("2. Authenticate user")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            username = input("Enter username: ")
            enroll_user(username)
        elif choice == "2":
            authenticate()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")
