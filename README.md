# DriveSafe – AI-Powered Driver Safety and Companion System

An AI-powered driver monitoring and companion system designed to improve road safety through computer vision, artificial intelligence, and intelligent driver assistance.

## Project Overview

DriveSafe is an AI-powered driver safety monitoring and companion system developed as part of the Independent Study Project II (ICT 321-2) at the Department of Information and Communication Technology, Faculty of Technological Studies, Uva Wellassa University of Sri Lanka.

The project aims to improve driver safety by monitoring driver behaviour, identifying potential signs of fatigue and distraction, and providing timely warnings. In addition, DriveSafe aims to introduce an offline-capable intelligent voice companion to enhance the driver's overall driving experience.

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

| Feature | Description | Status |
|---|---|---|
| Camera Module | Initializes the camera and captures video frames for monitoring. | Completed |
| Face Detection | Detects faces using the BlazeFace model. | Completed |
| Driver Tracking | Selects and tracks the initially selected driver's face. | Completed |
| Facial Landmark Detection | Extracts facial landmarks using MediaPipe Face Landmarker. | Completed |
| Eye Closure Detection | Uses 3D Eye Aspect Ratio (EAR) to identify eye closure. | Completed |
| Yawning Detection | Uses 3D Mouth Aspect Ratio (MAR) to identify prolonged mouth opening. | Completed |
| Driver Monitoring Integration | Integrates the implemented monitoring modules into a single application. | Completed |

### Features Under Development

| Feature | Description | Status |
|---|---|---|
| GUI Design | Design of the desktop interface, including the AI Companion and Dashboard screens. | Completed |
| Desktop GUI Development | Development of the graphical user interface based on the completed designs. | In Progress |
| Offline LLM | Initial development of the locally running language model functionality for the AI companion. | In Progress |

### Planned Features

| Feature | Description |
|---|---|
| Driver State Analysis | Combine monitoring results to determine the driver's overall condition. |
| Head Direction Detection | Monitor head orientation to identify potential driver distraction. |
| Warning System | Provide visual and audible warnings when unsafe driver behaviour is detected. |
| AI Voice Companion Integration | Integrate the offline LLM with voice interaction capabilities. |
| Desktop Dashboard Integration | Connect the dashboard with real-time driver monitoring information. |
| Driving History | Store and display previous driving events and monitoring records. |
| Emergency Contact Management | Allow configuration of designated emergency contacts. |
| Accident Detection | Use sensor data to identify potential accidents. |
| Emergency Notifications | Notify designated emergency contacts when an accident is detected and appropriate conditions are met. |
| Hardware Integration | Integrate suitable embedded hardware and sensors into the system. |

*Development statuses will be updated as the project progresses. Completed implementation does not necessarily indicate that final system testing and calibration have been completed.*

## Technologies Used

### Current Development

- **Python** – Primary programming language.
- **OpenCV** – Camera access and computer vision operations.
- **MediaPipe** – Facial landmark detection and processing.
- **NumPy** – Numerical computing and array operations.
- **TensorFlow Lite** – Runs the BlazeFace face detection model.
- **MediaPipe Tasks** – Provides the Face Landmarker functionality.

### Additional Technologies

The following technologies are intended for use in future development and system integration:

- **PySide6** – Desktop graphical user interface.
- **SQLite** – Local database management.
- **Offline LLM** – Local language model functionality for the AI companion.
- **ESP32** – Embedded hardware integration.
- **MPU6050** – Motion and acceleration sensing.
- **GPS and GSM Modules** – Location tracking and emergency communication.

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
- **face_detection.py** – Implements face detection using the BlazeFace model.
- **face_tracking.py** – Handles initial driver selection and tracking of the selected driver's face.
- **facial_landmarks.py** – Extracts facial landmarks using MediaPipe Face Landmarker.
- **eye_detection.py** – Calculates 3D Eye Aspect Ratio (EAR) and identifies prolonged eye closure.
- **mouth_detection.py** – Calculates 3D Mouth Aspect Ratio (MAR) and identifies prolonged mouth opening as a potential yawn.
- **utils.py** – Contains utility functions used by the project.
- **main.py** – Integrates the driver monitoring modules and runs the current monitoring application.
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

The planned development process includes:

1. **Increment 1 – Basic Driver Monitoring:** Camera integration, face detection, driver tracking, facial landmark detection, eye closure detection, and yawning detection.
2. **Increment 2 – Driver Safety:** Driver state analysis and warning mechanisms.
3. **Increment 3 – Desktop Dashboard and Database:** GUI development, database management, and monitoring information integration.
4. **Increment 4 – AI Voice Companion:** Offline LLM development and voice interaction.
5. **Increment 5 – Accident Detection and Emergency Notifications:** Hardware-based accident detection and emergency communication.
6. **Increment 6 – System Integration and Improvements:** Integration, testing, and improvements across the system.
7. **Increment 7 – Optional Robotic Integration:** Development of an optional robotic component, subject to available time and budget.

**Current Progress:**

- Increment 1 – Basic Driver Monitoring: Implementation completed.
- GUI Design: Completed.
- Desktop GUI Development: In Progress.
- Offline LLM Development: Initial development started.

The GUI and LLM components are being developed alongside the incremental driver monitoring work.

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