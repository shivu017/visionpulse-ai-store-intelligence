# Event Schema

Each generated store event follows this structure:

```json
{
  "id": 1,
  "event_type": "person_entered",
  "track_id": 4,
  "zone": "store_floor",
  "confidence": 0.87,
  "message": "Person with track ID 4 entered the scene.",
  "timestamp": "2026-06-01T12:00:00"
}
```

## Event Types

- person_entered
- person_exited
- zone_visited
- dwell_time_exceeded
- crowd_detected
- suspicious_idle

## Why Event Schema Matters

Raw detections are difficult for business teams to use. Events convert low-level bounding boxes into meaningful store intelligence.
