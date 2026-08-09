# 🛡️ VisionGuard AI

### AI-Powered PPE Detection & Workplace Safety Monitoring

VisionGuard AI is a computer vision-based workplace safety monitoring system that uses a custom-trained YOLOv8 object detection model to identify Personal Protective Equipment (PPE) in images and live webcam feeds.

The system detects workers and required safety equipment, evaluates PPE compliance, calculates a safety score, and identifies missing protective equipment.

---

## 🎯 Project Overview

Workplace safety often depends on workers consistently wearing the required Personal Protective Equipment.

VisionGuard AI automates this verification process using computer vision.

The system analyzes an image or live webcam stream and detects:

- 👷 Human
- ⛑️ Helmet
- 🦺 Vest
- 🧤 Gloves
- 🥾 Boots

Based on the detected PPE, the system evaluates compliance and calculates a safety score.

---

## ✨ Features

### 📷 Image PPE Detection

VisionGuard AI can analyze an image and:

- Detect humans
- Detect PPE equipment
- Draw bounding boxes around detected objects
- Display detection confidence scores
- Calculate PPE safety score
- Identify missing PPE

### 🎥 Live Webcam Detection

VisionGuard AI can process frames from a connected webcam in real time.

The system continuously:

1. Captures webcam frames
2. Runs YOLOv8 inference
3. Detects PPE
4. Evaluates PPE compliance
5. Calculates the safety score
6. Displays annotated detection results

Press **Q** to stop webcam detection.

### 🛡️ PPE Compliance Checking

The system evaluates four required PPE categories:

| PPE | Required |
|---|---|
| ⛑️ Helmet | Yes |
| 🦺 Vest | Yes |
| 🧤 Gloves | Yes |
| 🥾 Boots | Yes |

Each required PPE category contributes **25%** to the safety score.

### 📊 Safety Score

The safety score is calculated based on the required PPE detected.

For example:

```text
Helmet   ✅
Vest     ✅
Gloves   ❌
Boots    ❌

Safety Score: 50%
```

The system also identifies the PPE that is missing.

---

## 🧠 AI Model

VisionGuard AI uses a custom-trained **YOLOv8** object detection model.

### Detection Classes

| Class ID | Detection Class |
|---:|---|
| 0 | Boots |
| 1 | Gloves |
| 2 | Helmet |
| 3 | Human |
| 4 | Vest |

The trained model is stored at:

```text
app/models/best.pt
```

The model is loaded through the `Detector` module and is used for both image and webcam inference.

---

## 🏗️ System Architecture

```text
                         ┌─────────────────────┐
                         │      User Input     │
                         └──────────┬──────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
                    ▼                               ▼
           ┌─────────────────┐             ┌─────────────────┐
           │ Image Detection │             │ Webcam Detection│
           └────────┬────────┘             └────────┬────────┘
                    │                               │
                    └───────────────┬───────────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │      YOLOv8         │
                         │      best.pt        │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   PPE Detection     │
                         │                     │
                         │ Human               │
                         │ Helmet              │
                         │ Vest                │
                         │ Gloves              │
                         │ Boots               │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │ Compliance Checker  │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   Safety Score      │
                         │   Missing PPE       │
                         └─────────────────────┘
```

---

## 📁 Project Structure

```text
VisionGuard-AI/
│
├── app/
│   │
│   ├── assets/
│   │   └── test_images/
│   │
│   ├── models/
│   │   └── best.pt
│   │
│   ├── ppe_dataset/
│   │   ├── test/
│   │   ├── train/
│   │   └── valid/
│   │
│   ├── snapshots/
│   │
│   ├── compliance.py
│   ├── config.py
│   ├── database.py
│   ├── detector.py
│   ├── image_detector.py
│   ├── logger.py
│   ├── main.py
│   └── webcam_detector.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

> **Note:** The PPE dataset and generated files are excluded from version control through `.gitignore`.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Application development |
| **YOLOv8** | PPE object detection |
| **Ultralytics** | YOLO model framework |
| **OpenCV** | Image and webcam processing |
| **SQLite** | Local application database |
| **Loguru** | Application logging |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Vishnupriyaa0109/VisionGuard-AI.git
```

Move into the project directory:

```bash
cd VisionGuard-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

#### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running VisionGuard AI

Start the application using:

```bash
python -m app.main
```

The application provides the following options:

```text
==================================================
                 VisionGuard AI
==================================================

1. Detect PPE from Image
2. Detect PPE from Webcam
3. Exit
```

---

## 📷 Image Detection

Select:

```text
1
```

The application will ask for the path of the image to analyze.

Example:

```text
Enter image path:
C:\path\to\image.jpg
```

VisionGuard AI will then:

1. Load the image
2. Run YOLOv8 inference
3. Detect PPE
4. Calculate the safety score
5. Identify missing PPE
6. Display the annotated image

The output includes:

- Detection bounding boxes
- Class labels
- Confidence scores
- Safety score
- Detected PPE
- Missing PPE

---

## 🎥 Webcam Detection

Select:

```text
2
```

VisionGuard AI will access the connected webcam and process frames continuously.

The system performs:

```text
Webcam Frame
      ↓
YOLOv8 Inference
      ↓
PPE Detection
      ↓
Compliance Evaluation
      ↓
Safety Score
      ↓
Annotated Frame
```

Press:

```text
Q
```

to stop webcam detection.

---

## 📊 Example Result

A compliant worker might produce:

```text
Safety Score: 100%

Detected:
boots
gloves
helmet
human
vest

Missing:
None
```

A partially compliant worker might produce:

```text
Safety Score: 75%

Detected:
boots
helmet
human
vest

Missing:
gloves
```

A worker without the required PPE might produce:

```text
Safety Score: 0%

Detected:
human

Missing:
helmet, vest, gloves, boots
```

---

## 🔍 Detection Pipeline

VisionGuard AI follows a modular detection pipeline.

### Step 1 — Input

The system accepts either:

- An image
- A live webcam frame

### Step 2 — Image Processing

OpenCV reads the image or webcam frame and prepares it for inference.

### Step 3 — YOLOv8 Inference

The custom-trained YOLOv8 model analyzes the input and produces object detections.

### Step 4 — Class Identification

Detected objects are mapped to the trained classes:

```text
human
helmet
vest
gloves
boots
```

### Step 5 — PPE Compliance Evaluation

The detected classes are compared against the required PPE:

```text
helmet
vest
gloves
boots
```

### Step 6 — Safety Score

Each detected required PPE category contributes:

```text
25%
```

to the final safety score.

Therefore:

```text
4 PPE detected → 100%
3 PPE detected → 75%
2 PPE detected → 50%
1 PPE detected → 25%
0 PPE detected → 0%
```

### Step 7 — Visualization

The system uses OpenCV to display:

- Bounding boxes
- Object labels
- Confidence scores
- Safety score
- Missing PPE information

---

## 🧩 Project Modules

### `detector.py`

Responsible for the core YOLOv8 detection functionality.

Handles:

- Model loading
- Image/frame inference
- Detection results
- Detected class extraction

### `compliance.py`

Responsible for PPE compliance evaluation.

Handles:

- Required PPE definition
- Missing PPE identification
- Safety score calculation
- Compliance status

### `image_detector.py`

Handles image-based PPE detection.

### `webcam_detector.py`

Handles live webcam PPE detection.

### `database.py`

Provides SQLite database initialization and database-related functionality.

### `logger.py`

Provides application logging.

### `config.py`

Stores application configuration such as application name and version.

### `main.py`

Acts as the application entry point and provides the main user interface.

---

## ⚠️ Current Limitations

The current version focuses on the core PPE detection and compliance pipeline.

Current limitations include:

- Detection accuracy depends on the quality and coverage of the training data.
- PPE may not be detected when objects are heavily occluded.
- Very small PPE objects may be difficult to detect.
- Detection performance depends on available hardware.
- The safety score is based on class detection rather than individual worker-level PPE association.
- The current application is primarily a local desktop application.

---

## 🚀 Future Roadmap

The current version provides the core detection pipeline. Future development can extend VisionGuard AI into a more complete workplace safety monitoring platform.

### Planned Features

- [ ] Detection history and inspection logging
- [ ] Improved safety-status visualization
- [ ] Video file detection
- [ ] Safety monitoring dashboard
- [ ] Detection analytics
- [ ] Automated inspection reports
- [ ] Real-time alerts for missing PPE
- [ ] Multi-camera monitoring
- [ ] Worker-level PPE compliance tracking
- [ ] Production deployment
- [ ] REST API integration
- [ ] Web-based monitoring interface

---

## 📌 Project Status

**Current Version:** `1.0.0`

### Current Capabilities

| Capability | Status |
|---|---|
| YOLOv8 PPE Detection | ✅ |
| Custom PPE Model | ✅ |
| Image Detection | ✅ |
| Webcam Detection | ✅ |
| Human Detection | ✅ |
| Helmet Detection | ✅ |
| Vest Detection | ✅ |
| Gloves Detection | ✅ |
| Boots Detection | ✅ |
| PPE Compliance | ✅ |
| Safety Score | ✅ |
| Missing PPE Detection | ✅ |
| Detection History | Planned |
| Dashboard | Planned |
| Video Detection | Planned |
| Automated Reports | Planned |

---

## 👩‍💻 Author

### Vishnu Priya Yannam

MSc Data Science & Analytics

GitHub:  
https://github.com/Vishnupriyaa0109

---

## 📄 License

This project is licensed under the terms provided in the repository's `LICENSE` file.

---

## ⭐ Acknowledgements

- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
- [OpenCV](https://opencv.org/)