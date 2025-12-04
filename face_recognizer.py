import face_recognition
import os
import cv2
import numpy as np

class FaceRecognizer:
    def __init__(self, known_faces_dir):
        self.known_face_encodings = []
        self.known_face_names = []
        self.known_faces_dir = known_faces_dir
        print("Learning known faces...")
        self._learn_faces()

    def _learn_faces(self):
        if not os.path.exists(self.known_faces_dir):
            print(f"Error: Known faces directory not found at '{self.known_faces_dir}'")
            print("Please create it and add images of people to recognize.")
            return

        # Define allowed image extensions
        allowed_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp')

        for filename in os.listdir(self.known_faces_dir):
            if not filename.lower().endswith(allowed_extensions):
                print(f"Skipping non-image file: {filename}")
                continue
            try:
                image_path = os.path.join(self.known_faces_dir, filename)
                image = face_recognition.load_image_file(image_path)
                # Assuming one face per image
                face_encoding_list = face_recognition.face_encodings(image)
                
                if face_encoding_list:
                    face_encoding = face_encoding_list[0]
                    # Use the filename (without extension) as the name
                    name = os.path.splitext(filename)[0].replace("_", " ").title()
                    self.known_face_encodings.append(face_encoding)
                    self.known_face_names.append(name)
                    print(f"Learned face: {name}")
                else:
                    print(f"Warning: No face found in {filename}. Skipping.")
            except Exception as e:
                print(f"Error processing {filename}: {e}")
        
        if not self.known_face_names:
            print("Warning: No faces were learned. The system will not be able to recognize anyone.")
            print(f"Please add images to the '{self.known_faces_dir}' folder.")

    def process_frame(self, frame):
        # Convert the image from BGR color (which OpenCV uses) to RGB color
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Find all the faces and face encodings in the current frame
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        recognized_names = []
        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"

            face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]
            
            if name != "Unknown":
                recognized_names.append(name)

            # No scaling needed as we are processing the full frame
            top, right, bottom, left = face_location

            # Draw a box around the face
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
            # Draw a label with a name below the face
            cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)

        return frame, recognized_names
