from datetime import datetime
from pathlib import Path
from time import sleep

from picamera2 import Picamera2

folder = Path.home() / "Pictures"
folder.mkdir(exist_ok=True)
output = folder / datetime.now().strftime("aiot-%Y%m%d-%H%M%S-%f.jpg")
with Picamera2() as camera:
    camera.configure(camera.create_still_configuration(main={"size": (1920, 1080)}))
    camera.start()
    sleep(1)
    camera.capture_file(str(output))
print(output, output.stat().st_size, "bytes")
