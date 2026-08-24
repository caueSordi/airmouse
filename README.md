# THE Air Mouse

A virtual mouse controlled entirely through hand gestures using a webcam.

This project uses **MediaPipe Hand Landmarker** to track hand landmarks and translate hand movements and gestures into mouse actions.

Basically: point at your screen with your hand and pretend you are in a sci-fi movie.

---

## ✨ Features

- 🖱️ Control mouse movement using hand movement

- Multiple hand gestures recognized
- Real-time hand tracking through a webcam
-  Smoothed mouse movement to reduce jitter
- Adjustable mouse sensitivity


- 👊 Left click using a fist
- 🖕 Right click using the middle-finger
- ✋ Open hand activates mouse movement

- 🐧 Designed and tested on Linux + Wayland

---

##  How it works

The project uses a webcam to capture frames and **MediaPipe Hand Landmarker** to detect the position of the hand.

MediaPipe provides **21 landmarks** for each detected hand. (only works with one hand)

The project uses these landmarks to determine which fingers are extended and classify the current gesture.

The index finger tip is then used as the reference point for mouse movement.

### Mouse movement

When an `OPEN_HAND` gesture is detected, the movement of the index finger is converted into relative mouse movement.

A smoothing filter is applied to reduce small variations caused by camera noise and natural hand movement.

```text
Webcam
   │
   ▼
OpenCV
   │
   ▼
MediaPipe
   │
   ▼
Hand Landmarks
   │
   ▼
Gesture Detection
   │
   ├── OPEN_HAND ──► Mouse Movement
   ├── FIST ───────► Left Click
   └── MIDDLE ─────► Right Click