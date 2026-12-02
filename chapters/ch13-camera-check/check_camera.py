from picamera2 import Picamera2

with Picamera2() as camera:
    config = camera.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
    camera.configure(config)
    camera.start()
    frame = camera.capture_array()
    print("取得影格", frame.shape)
