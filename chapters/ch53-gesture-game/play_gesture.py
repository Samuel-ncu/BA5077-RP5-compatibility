import random
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python as tasks
from mediapipe.tasks.python import vision

def gesture_name(points):
    fingers = [points[tip].y < points[joint].y
               for tip, joint in ((8, 6), (12, 10), (16, 14), (20, 18))]
    if all(fingers):
        return 'paper'
    if not any(fingers):
        return 'rock'
    if fingers == [True, True, False, False]:
        return 'scissors'
    return 'unknown'


def game_result(player, computer):
    wins_against = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
    if player == computer:
        return 'draw'
    return 'win' if wins_against[player] == computer else 'lose'


def main():
    IMAGE_NAME = 'facehand-board.png'
    repo = Path.home() / 'ba5077'
    model = repo / 'models' / 'hand_landmarker.task'
    if not model.is_file() or not model.stat().st_size:
        raise FileNotFoundError(f'Missing task model: {model}')
    image_path = repo / '教材' / '圖檔' / IMAGE_NAME
    data = np.frombuffer(image_path.read_bytes(), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
    if image is None:
        raise ValueError(f'Cannot read image: {image_path}')
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    sample = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    options = vision.HandLandmarkerOptions(
        base_options=tasks.BaseOptions(model_asset_path=str(model)), num_hands=1)
    with vision.HandLandmarker.create_from_options(options) as detector:
        hands = detector.detect(sample).hand_landmarks

    if not hands:
        print('no hand detected')
        return
    gesture = gesture_name(hands[0])
    print('gesture:', gesture)
    if gesture == 'unknown':
        return
    computer = random.choice(('rock', 'paper', 'scissors'))
    print('computer:', computer)
    print('result:', game_result(gesture, computer))


if __name__ == '__main__':
    main()
