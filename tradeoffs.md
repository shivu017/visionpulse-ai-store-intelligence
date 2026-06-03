# Tradeoffs and Engineering Decisions

## YOLOv8
Chosen because it is fast, accurate, easy to integrate, and suitable for real-time object detection.

## Centroid Tracker
Used for a lightweight hackathon prototype. It is easy to understand and avoids heavy dependencies.

In production, ByteTrack or DeepSORT would be better for occlusion and crowded scenes.

## SQLite
Chosen for quick local setup and portability.

In production, PostgreSQL would be preferred.

## Streamlit
Chosen for fast dashboard development.

In production, React or Next.js can be used for a scalable frontend.

## Edge Cases

- Occlusion can cause ID switches.
- Low-light footage may reduce detection accuracy.
- Crowded scenes may cause missed detections.
- Camera angle affects entry/exit counting.
- Duplicate tracking IDs may appear when people leave and re-enter.
