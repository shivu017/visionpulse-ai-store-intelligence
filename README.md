# VisionPulse AI – Real-Time Store Intelligence System

VisionPulse AI is an AI-powered retail store intelligence system for the Purplle Tech Challenge 2026 Round 2.

It processes CCTV/store video footage, detects and tracks customers, generates store intelligence events, exposes analytics APIs, and visualizes insights on a Streamlit dashboard.

## Features

- Person detection using YOLOv8
- Multi-object tracking using lightweight centroid tracking
- Customer entry/exit event generation
- Dwell time monitoring
- Crowd detection
- Suspicious idle anomaly detection
- FastAPI backend
- SQLite database
- Streamlit dashboard
- Modular production-style project structure

## Tech Stack

- Python
- OpenCV
- Ultralytics YOLO
- FastAPI
- SQLite
- SQLAlchemy
- Streamlit
- Pandas
- Matplotlib

## Project Structure

```text
visionpulse-ai-store-intelligence/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── api/
│       └── routes.py
├── vision/
│   ├── config.py
│   ├── detector.py
│   ├── tracker.py
│   ├── event_generator.py
│   └── video_processor.py
├── dashboard/
│   └── app.py
├── docs/
│   ├── architecture.md
│   ├── event_schema.md
│   └── tradeoffs.md
├── data/
│   ├── videos/
│   └── output/
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone or unzip the project

```bash
cd visionpulse-ai-store-intelligence
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FastAPI backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

### 5. Process a video

Place your CCTV/store video inside:

```text
data/videos/input.mp4
```

Then run:

```bash
python -m vision.video_processor --source data/videos/input.mp4
```

For webcam:

```bash
python -m vision.video_processor --source 0
```

Processed output video will be saved in:

```text
data/output/processed_output.mp4
```

### 6. Run dashboard

Open another terminal:

```bash
streamlit run dashboard/app.py
```

Dashboard URL:

```text
http://localhost:8501
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Health check |
| `/events` | GET | List generated events |
| `/anomalies` | GET | List anomaly events |
| `/analytics/footfall` | GET | Footfall analytics |
| `/analytics/dwell-time` | GET | Dwell time analytics |
| `/analytics/crowd` | GET | Crowd analytics |

## Event Types

- `person_entered`
- `person_exited`
- `zone_visited`
- `dwell_time_exceeded`
- `crowd_detected`
- `suspicious_idle`

## Demo Video Recording Plan

Record your screen and show:

1. GitHub project structure
2. Backend running with `uvicorn`
3. Swagger docs at `/docs`
4. Video processing command running
5. Processed video with bounding boxes and tracking IDs
6. Streamlit dashboard showing events and analytics

Suggested demo title:

```text
Purplle Tech Challenge 2026 – VisionPulse AI Demo
```

## Important Submission Note

Do not upload CCTV datasets or video files to GitHub.

This project excludes videos, model weights, virtual environment, and cache files using `.gitignore`.

## Future Improvements

- Replace centroid tracker with ByteTrack/DeepSORT
- Kafka-based event streaming
- Redis caching
- PostgreSQL production database
- Multi-camera support
- Zone heatmap analytics
- Cloud deployment
- Edge AI optimization
