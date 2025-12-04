import cv2
import argparse
from ultralytics import YOLO
from collections import defaultdict
from face_recognizer import FaceRecognizer
from alert_system import send_alert

# --- Constants ---
# A list of class IDs from the COCO dataset that we want to detect and count.
# Full list of COCO classes can be found online.
# 0: person, 1: bicycle, 2: car, 3: motorcycle, 5: bus, 7: truck, 47: knife
OBJECTS_TO_DETECT_AND_COUNT = [0, 1, 2, 3, 5, 7, 47]

# A subset of the above classes that should trigger a threat alert.
DANGEROUS_OBJECT_CLASSES = [
    47,  # knife
]

def main(video_source):
    """
    Main function to run the facial recognition and object detection system.
    """
    # Initialize the Face Recognizer
    recognizer = FaceRecognizer(known_faces_dir='known_faces')

    # Initialize YOLO model for object detection
    print("Loading YOLO model...")
    model = YOLO('yolov8n.pt')
    class_names = model.names
    print("YOLO model loaded.")

    # Initialize video capture
    try:
        cap_source = int(video_source)
    except ValueError:
        cap_source = video_source
        
    cap = cv2.VideoCapture(cap_source)

    if not cap.isOpened():
        print(f"Error: Could not open video source: {video_source}")
        return

    print("Starting video stream. Press 'q' to quit.")

    last_detected_person_name = "No person detected"

    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of video stream or cannot read frame.")
            break

        recognized_names = []
        detected_objects_for_alert = []
        object_counts = defaultdict(int)
        processed_frame = frame # Initialize with the original frame

        # --- 1. Facial Recognition ---
        processed_frame, recognized_names = recognizer.process_frame(frame)
        if recognized_names:
            print(f"Detected person(s): {', '.join(recognized_names)}.")
            last_detected_person_name = ', '.join(recognized_names)
        else:
            last_detected_person_name = "No person detected"

        if "Unknown" in recognized_names:
            alert_message = "Unknown person detected!"
            print(alert_message)
            send_alert(alert_message)

        # --- 2. Object Detection and Counting ---
        results = model(processed_frame, verbose=False)
        result = results[0]
        
        detected_objects_for_alert = []
        object_counts = defaultdict(int)

        for box in result.boxes:
            class_id = int(box.cls)
            
            if class_id in OBJECTS_TO_DETECT_AND_COUNT:
                # Increment count for the detected object class
                object_counts[class_names[class_id]] += 1

                # Get bounding box coordinates and confidence
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf)
                
                # Draw bounding box and label
                cv2.rectangle(processed_frame, (x1, y1), (x2, y2), (0, 255, 255), 2)
                label = f"{class_names[class_id]} {confidence:.2f}"
                cv2.putText(processed_frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

                # Check if the object is dangerous and should trigger an alert
                if class_id in DANGEROUS_OBJECT_CLASSES:
                    detected_objects_for_alert.append(f"{class_names[class_id]} (Confidence: {confidence:.2f})")

        # Send alert for dangerous objects
        if detected_objects_for_alert:
            alert_message = f"Violence detected: {', '.join(detected_objects_for_alert)}."
            print(alert_message)
            send_alert(alert_message)

        # --- 3. Display Counts ---
        y_offset = 30
        for obj_name, count in sorted(object_counts.items()):
            text = f"{obj_name}: {count}"
            cv2.putText(processed_frame, text, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            y_offset += 30

        # Display last detected person name
        cv2.putText(processed_frame, f"Last Detected: {last_detected_person_name}", (10, y_offset + 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        # --- 4. Display the final frame ---
        cv2.imshow('SafeLens - Threat Detection', processed_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Video stream stopped.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Facial Recognition and Object Detection Alert System.")
    parser.add_argument(
        '--video', 
        type=str, 
        default='0', 
        help="Path to a video file or '0' for webcam."
    )
    args = parser.parse_args()
    
    import os
    abspath = os.path.abspath(__file__)
    dname = os.path.dirname(abspath)
    os.chdir(dname)

    main(args.video)