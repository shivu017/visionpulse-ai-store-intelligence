# Architecture

VisionPulse AI follows a modular event-driven architecture.

## Pipeline

1. CCTV video input
2. Frame extraction using OpenCV
3. Person detection using YOLOv8
4. Tracking using centroid-based tracking
5. Event generation
6. SQLite persistence
7. FastAPI analytics layer
8. Streamlit visualization layer

## Components

### Vision Layer
Responsible for detection, tracking, and event creation.

### Backend Layer
Exposes REST APIs for events, anomalies, and analytics.

### Storage Layer
Uses SQLite for hackathon simplicity. Can be replaced with PostgreSQL.

### Dashboard Layer
Streamlit dashboard displays metrics, events, charts, and alerts.

## Production Scaling

For production:
- Kafka can be used for event streaming
- Redis can cache live metrics
- PostgreSQL can store normalized events
- Docker can package services
- Multi-camera support can be added with camera IDs
