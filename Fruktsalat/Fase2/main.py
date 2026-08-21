import cv2

from camera import Camera


def main() -> None:
    camera = Camera(width=224, height=224)

    try:
        camera.start()

        frame = camera.capture()

        print(f"Bildestørrelse: {frame.shape}")
        print(f"Datatype: {frame.dtype}")
        print(f"Minste pikselverdi: {frame.min()}")
        print(f"Største pikselverdi: {frame.max()}")

        # Picamera2 gir RGB, mens cv2.imwrite forventer BGR.
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        cv2.imwrite("camera_frame.jpg", frame_bgr)

        print("Lagret camera_frame.jpg")

    finally:
        camera.close()


if __name__ == "__main__":
    main()