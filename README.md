# DriveSafe – AI-Powered Driver Safety and Companion System

An AI-powered driver monitoring and companion system designed to improve road safety through computer vision, artificial intelligence, and intelligent driver assistance.

## Project Overview

DriveSafe is an AI-powered driver safety monitoring and companion system developed as part of the Independent Study Project II (ICT 321-2) at the Department of Information and Communication Technology, Faculty of Technological Studies, Uva Wellassa University of Sri Lanka.

The project aims to improve driver safety by monitoring driver behaviour, identifying potential signs of fatigue and distraction, and providing timely warnings. In addition, DriveSafe aims to introduce an intelligent voice companion to enhance the driver's overall driving experience.

The system combines computer vision, artificial intelligence, and embedded systems to develop an integrated driver assistance solution.

## Project Objectives

- Develop an AI-based driver monitoring system using computer vision.
- Detect and track the driver's face.
- Identify facial characteristics that can be used for fatigue and distraction monitoring.
- Develop mechanisms to detect drowsiness and distracted driving.
- Provide appropriate warnings to improve driver awareness.
- Develop an intelligent voice companion for driver interaction.
- Integrate hardware components for accident detection and emergency notifications.
- Provide a desktop dashboard for monitoring and managing system activities.

## Key Features and Development Status

DriveSafe is being developed incrementally. The following table represents the current implementation status.

### Implemented Features

| Feature                   | Description                               | Status    |
| ------------------------- | ----------------------------------------- | --------- |
| Face Detection            | Detects faces through a connected camera. | Completed |
| Facial Landmark Detection | Detects facial landmarks using MediaPipe. | Completed |

### Partially Implemented Features

| Feature            | Description                                                          | Status      |
| ------------------ | -------------------------------------------------------------------- | ----------- |
| Driver Tracking    | Initial implementation for selecting and tracking the driver's face. | In Progress |
| AI Voice Companion | Initial development of the intelligent companion functionality.      | In Progress |

### Features Under Development

| Feature           | Description                                                                           | Status      |
| ----------------- | ------------------------------------------------------------------------------------- | ----------- |
| Desktop Dashboard | Development of the graphical interface for monitoring and interacting with DriveSafe. | In Progress |

### Planned Features

| Feature                  | Description                                                                                           |
| ------------------------ | ----------------------------------------------------------------------------------------------------- |
| Eye Closure Detection    | Identify prolonged eye closure as a potential sign of driver fatigue.                                 |
| Yawning Detection        | Identify yawning behaviour as another potential indicator of fatigue.                                 |
| Head Direction Detection | Monitor head orientation to identify potential driver distraction.                                    |
| Warning System           | Provide visual and audible warnings when unsafe driver behaviour is detected.                         |
| Accident Detection       | Use sensor data to identify potential accidents.                                                      |
| Emergency Notifications  | Notify designated emergency contacts when an accident is detected and appropriate conditions are met. |
| Hardware Integration     | Integrate suitable embedded hardware and sensors into the system.                                     |

*Development statuses will be updated as the project progresses.*

## Technologies Used

### Current Development

- **Python** – Primary programming language.
- **OpenCV** – Camera access and computer vision operations.
- **MediaPipe** – Face detection and facial landmark detection.
- **NumPy** – Numerical computing and array operations.
- **MediaPipe Tasks** – Facial landmark processing.
- **TensorFlow Lite models** – Model assets used by the current face detection implementation.

### Additional Technologies

The following technologies are intended for use in future development and system integration:

- **PySide6** – Desktop graphical user interface.
- **SQLite** – Local database management.
- **ESP32** – Embedded hardware integration.
- **MPU6050** – Motion and acceleration sensing.
- **GPS and GSM modules** – Location tracking and emergency communication.

## Project Structure

```text
AI-Driver-Safety-and-Companion/
│
├── driver_monitoring/
│   ├── __init__.py
│   ├── camera.py
│   ├── eye_detection.py
│   ├── face_detection.py
│   ├── face_tracking.py
│   ├── facial_landmarks.py
│   ├── main.py
│   ├── mouth_detection.py
│   └── utils.py
│
├── models/
│   ├── blaze_face_short_range.tflite
│   └── face_landmarker.task
│
├── .gitignore
├── README.md
└── requirements.txt
```

### Main Components

- **camera.py** – Handles camera initialization, frame capture, and camera resource management.
- **face_detection.py** – Implements face detection.
- **face_tracking.py** – Contains the initial driver face tracking implementation.
- **facial_landmarks.py** – Detects facial landmarks using MediaPipe.
- **eye_detection.py** – Module reserved for eye-related detection functionality.
- **mouth_detection.py** – Module reserved for mouth-related detection functionality.
- **utils.py** – Utility functions used by the project.
- **main.py** – Main entry point for the current driver monitoring implementation.
- **models/** – Contains the machine learning model assets required by the monitoring system.

## Installation and Setup

Follow these steps to set up DriveSafe locally.

### 1. Clone the Repository

```bash
git clone https://github.com/sahan-prabodha/AI-Driver-Safety-and-Companion.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Driver-Safety-and-Companion
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Project

After completing the installation steps, run the current driver monitoring implementation from the project root directory:

```bash
python -m driver_monitoring.main
```

Make sure your camera is connected and accessible.

To close the camera window, use the `Q` key.

## Project Development

DriveSafe is being developed incrementally as part of the Independent Study Project II.

The development process includes:

1. Driver monitoring and facial analysis.
2. Driver safety and warning mechanisms.
3. Desktop dashboard and database integration.
4. AI voice companion development.
5. Accident detection and emergency notification integration.
6. System integration and testing.
7. Optional Robotic Integration (Subject to available time and budget)

The current implementation focuses on the initial driver monitoring functionality. Other components are being developed progressively.

## Project Team

**Group No:** 09

**Degree Programme:** Bachelor of Information and Communication Technology (Honours)

**Department:** Department of Information and Communication Technology

**Faculty:** Faculty of Technological Studies

**University:** Uva Wellassa University of Sri Lanka

**Project Supervisor:** Mr. R.P.P.D. Rajakaruna

### Team Members

1. H.G. Sahan Prabodha
2. G. Yasuru Dhanushka Dilshan
3. M.N.P. Risla
4. R. Sandeepa
5. R.P.D.K.R. Rajapaksha

## Future Enhancements

Future development aims to introduce:

- More advanced driver fatigue and distraction detection.
- Improved driver tracking and monitoring accuracy.
- Real-time audible and visual warning mechanisms.
- A fully integrated desktop dashboard.
- An offline-capable intelligent voice companion.
- Hardware-based accident detection.
- GPS-based location tracking and emergency notifications.
- Comprehensive driving history and event management.

## License

No open-source license has been specified for this project yet. Please contact the project team before reusing or redistributing the code.
