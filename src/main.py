import cv2

from mouse_controller import MouseController

from hands import Hands

from gesture import (
    detect_gesture,
    thumb_up,
    index_up,
    middle_up,
    ring_up,
    pinky_up
)


def main():

    # Open camera

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Could not open camera.")
        return

    print("Camera opened successfully!")

    # Initialize hand detector

    hand_detector = Hands(
        "models/hand_landmarker.task"
    )

    # Initialize mouse controller

    mouse = MouseController()

    # MediaPipe timestamp in milliseconds

    timestamp = 0

    # Last detected gesture

    last_gesture = None

    # Last index finger position

    last_x = None
    last_y = None

    # Smoothed mouse movement

    smooth_dx = 0
    smooth_dy = 0

    # Mouse movement sensitivity

    sensitivity_x = 1800
    sensitivity_y = 1800

    # Movement smoothing

    smoothing = 0.35

    # Small movement deadzone

    deadzone = 0.0008

    # Main loop

    while True:

        success, frame = camera.read()

        if not success:
            print("Error: Could not read frame.")
            break

        # Mirror camera image

        frame = cv2.flip(frame, 1)

        # Increment timestamp for each frame

        timestamp += 1

        # Hand processing

        results = hand_detector.process(
            frame,
            timestamp
        )

        # Landmark detection

        if results.hand_landmarks:

            hand = results.hand_landmarks[0]

            # Detect individual fingers

            thumb = thumb_up(hand)
            index = index_up(hand)
            middle = middle_up(hand)
            ring = ring_up(hand)
            pinky = pinky_up(hand)

            # Detect gesture

            gesture = detect_gesture(hand)

            # Only print when gesture changes

            if gesture != last_gesture:

                print(
                    "Detected gesture:",
                    gesture
                )

                # Left click

                if gesture == "FIST":
                    mouse.left_click()

                # Right click

                elif gesture == "MIDDLE":
                    mouse.right_click()

                last_gesture = gesture

            # Get index finger tip

            index_tip = hand[8]

            current_x = index_tip.x
            current_y = index_tip.y

            # Initialize previous position

            if last_x is None:

                last_x = current_x
                last_y = current_y

            # Calculate movement

            dx = current_x - last_x
            dy = current_y - last_y

            # Ignore extremely small movements

            if abs(dx) < deadzone:
                dx = 0

            if abs(dy) < deadzone:
                dy = 0

            # Smooth mouse movement

            smooth_dx = (
                smooth_dx * (1 - smoothing)
                + dx * smoothing
            )

            smooth_dy = (
                smooth_dy * (1 - smoothing)
                + dy * smoothing
            )

            # Move mouse only while using open hand

            if gesture == "OPEN_HAND":

                mouse.move(
                    smooth_dx * sensitivity_x,
                    smooth_dy * sensitivity_y
                )

            # Stop smoothing when not controlling mouse 

            else:

                smooth_dx = 0
                smooth_dy = 0

            # Save current position to prevent random jumps

            last_x = current_x
            last_y = current_y

            # Display gesture on camera

            cv2.putText(
                frame,
                gesture,
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0, 255, 0),
                3
            )

        else:

            # Reset tracking when no hand is detected

            last_gesture = None

            last_x = None
            last_y = None

            smooth_dx = 0
            smooth_dy = 0

        # Draw landmarks on frame

        hand_detector.draw(
            frame,
            results
        )

        # Show camera

        cv2.imshow(
            "Air Mouse",
            frame
        )

        # ESC for exit

        if cv2.waitKey(1) & 0xFF == 27:
            break

    # Cleanup

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()