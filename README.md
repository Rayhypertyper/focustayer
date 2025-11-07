# Focus Tayer

A Python script that uses your webcam to detect if you are looking down (e.g., at your phone) and plays a motivational sound to remind you to stay focused.

## How it works

The script uses `OpenCV` to capture video from the webcam and `MediaPipe` to detect facial landmarks. By tracking the relative position of landmarks on the chin and nose, it determines if the user's head is tilted downwards.

If a "distracted" state is detected for more than 5 seconds, it plays a sound and displays a message on the screen.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd focustayer
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the script:**
    ```bash
    python main.py
    ```

**Note:** You will need a `motivation.wav` file in the same directory for the audio alert to work.