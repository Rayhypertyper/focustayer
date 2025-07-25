# FocusTayer - Focus Tracking Application

A real-time focus tracking application that uses computer vision to monitor head position and determine if the user is focused or distracted. The app provides audio alerts when distraction is detected.

## Features

- Real-time face detection using MediaPipe
- Focus state detection based on head position (chin-to-nose distance)
- Audio alerts when distraction is detected
- Visual feedback with text overlays
- Camera feed display with status indicators

## How It Works

The application analyzes the distance between facial landmarks (chin and nose) to determine head position:
- **Focused**: When chin-to-nose distance is above 0.08 (upright head position)
- **Distracted**: When chin-to-nose distance is below 0.08 (head tilted down, looking at phone)

When distraction is detected for more than 5 seconds, the app displays warning messages and plays motivational audio.

## Requirements

### Python Libraries
- `opencv-python` - Computer vision and camera operations
- `mediapipe` - Face mesh detection and facial landmark tracking
- `pygame` - Audio playback for alerts

### Additional Files
- `motivation.wav` - Audio file for distraction alerts (must be in the same directory)

## Installation

1. Install Python 3.7 or higher
2. Install required libraries:
   ```bash
   pip install opencv-python mediapipe pygame
   ```
3. Place the `motivation.wav` audio file in the same directory as `main.py`

## Usage

1. Run the application:
   ```bash
   python main.py
   ```
2. Position yourself in front of the camera
3. The app will display:
   - "Focused" (green text) when you're sitting upright
   - "Distracted" (red text) when you're looking down
   - "GET OFF YOUR PHONE" warning after 5 seconds of distraction

## Configuration

- **Detection Threshold**: Modify the `0.08` value in the code to adjust sensitivity
- **Alert Delay**: Change the `5` second delay in `time.time() - start_time > 5`
- **Sample Window**: Adjust `maxlen=167` in the deque for different averaging periods

## Technical Details

- Uses MediaPipe Face Mesh for 468 facial landmarks
- Tracks landmarks: nose (4), forehead (10), chin (152), left head (103)
- Calculates moving average of chin-to-nose distance
- Camera resolution: 640x480 pixels

## Notes

- The detection threshold (0.08) may need adjustment for different users
- Works best with good lighting conditions
- Requires webcam access
- Press 'q' to quit (if you add the quit functionality)

## Troubleshooting

- **Camera not showing**: Check if another application is using the camera
- **No face detection**: Ensure good lighting and face visibility
- **Audio not playing**: Check if `motivation.wav` exists in the directory
- **App freezing**: The current version has broad exception handling that may hide errors

## Future Improvements

- Dynamic calibration for different users
- Better error handling and logging
- GUI controls for threshold adjustment
- Multi-user support
- Data logging and analytics
