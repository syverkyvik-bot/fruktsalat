import time

from picamera2 import Picamera2


class Camera:
    def __init__(self, width: int = 224, height: int = 224) -> None:
        self.picam = Picamera2()

        configuration = self.picam.create_preview_configuration(
            main={
                "size": (width, height),
                "format": "RGB888",
            }
        )

        self.picam.configure(configuration)

    def start(self) -> None:
        self.picam.start()

        # La automatisk eksponering og hvitbalanse stabilisere seg.
        time.sleep(2)

    def capture(self):
        """Returnerer ett RGB-bilde som en NumPy-array."""
        return self.picam.capture_array("main")

    def close(self) -> None:
        self.picam.stop()
        self.picam.close()