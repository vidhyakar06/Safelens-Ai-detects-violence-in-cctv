# SafeLens: Facial Recognition and Threat Detection Alert System

This project uses computer vision to identify specific individuals and potentially dangerous objects from a webcam or video file. When a known person or a threat is detected, it sends an SMS alert to a configured phone number.

## Features

- **Facial Recognition:**
    - Learns faces from a folder of images.
    - Real-time facial recognition from a live webcam feed or video file.
    - Draws a box around recognized faces and labels them with their name.
- **Object Detection and Counting:**
    - Uses the YOLOv8 model to detect and count common objects in real-time.
    - Detects: `person`, `car`, `bicycle`, `motorcycle`, `bus`, `truck`, and `knife`.
    - Displays a live count of detected objects on the screen.
    - Draws a box around all detected objects and labels them.
- **Threat Alert System:**
    - Sends an SMS alert specifically when a `knife` is detected.
    - Also sends alerts for recognized faces.

## Setup and Installation

**1. Prerequisites:**
- Python 3.8 or newer.
- A webcam (if you want to use the live feed).

**2. Install Dependencies:**
- Open a terminal or command prompt.
- Navigate to the project directory (`cd C:\Users\dhara\Safelens`).
- Install the required Python packages by running:
  ```bash
  pip install -r requirements.txt
  ```
- **IMPORTANT:** The `dlib` library is large and may take several minutes to install, as it needs to be compiled on your machine. Please be patient.

**3. Create the Face Database (for Facial Recognition):**
- This is a critical step for facial recognition to work.
- Navigate to the `C:\Users\dhara\Safelens\known_faces` folder.
- Place image files of the people you want to recognize into this folder.
- **Rules:**
    - Use one clear picture per person.
    - The name of the file will be used as the person's name. For example, an image named `elon_musk.jpg` or `Elon_Musk.png` will be recognized and labeled as `Elon Musk`.

**4. Configure SMS Alerts (`config.py`):**
- Open the `config.py` file.
- Fill in your `SENDER_EMAIL`, `SENDER_APP_PASSWORD`, and the recipient's phone number and carrier information.

## How to Run the Application

1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd C:\Users\dhara\Safelens
   ```
3. Run the `main.py` script.

   **To use your webcam:**
   ```bash
   python main.py
   ```

   **To use a video file:**
   ```bash
   python main.py --video "path/to/your/video.mp4"
   ```

4. When the program starts, it will first load the face database and the YOLO model. Watch the console for progress. Then, the video window will appear. Press **'q'** to stop the application.

## How It Works

- **face_recognition library**: This powerful library handles the core logic of finding facial features in images, comparing them, and identifying matches.
- **Ultralytics YOLOv8**: A state-of-the-art object detection model used to find potential threats in the video stream.
- **OpenCV**: Captures and displays the video feed.
- **smtplib**: Sends the email alert when a known person or a threat is found.