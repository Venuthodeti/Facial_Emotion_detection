# Facial Emotion Detection

A real-time facial emotion recognition project using **Python, OpenCV, and FER**. The application accesses the webcam, detects faces, and identifies the dominant emotion in real time.

## Features

* Real-time webcam access
* Face detection
* Facial emotion recognition
* Emotion confidence score
* Bounding box around detected faces
* Press **Q** to exit the application

## Technologies Used

* Python 3.13
* OpenCV
* FER (Facial Expression Recognition)
* TensorFlow
* MTCNN

## Emotions Detected

The model can recognize emotions such as:

* Angry
* Disgust
* Fear
* Happy
* Sad
* Surprise
* Neutral

## Project Structure

```text
Facial_Emotion_detection/
│
├── Facial_emotion_detection.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Facial_Emotion_detection.git
```

### 2. Open the project directory

```bash
cd Facial_Emotion_detection
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Requirements

The project requires the following Python packages:

```text
opencv-python
fer
tensorflow
mtcnn
```

## Run the Project

Run the following command:

```bash
python Facial_emotion_detection.py
```

The webcam will open and the application will detect faces and display the predicted emotion with its confidence score.

### Exit

Press **Q** while the camera window is active to stop the program.

## How It Works

```text
Webcam
   ↓
OpenCV
   ↓
RGB Image Conversion
   ↓
FER Emotion Detection
   ↓
Face Detection + Emotion Prediction
   ↓
Display Result
```

## Example Output

The application displays a bounding box around the detected face along with the predicted emotion and confidence score.

Example:

```text
Happy: 0.87
```

## Future Improvements

* Improve emotion recognition accuracy
* Add support for multiple faces
* Save emotion detection results
* Add emotion statistics and graphs
* Build a graphical user interface
* Deploy as a web application

## Author

**Venu Thodeti**

