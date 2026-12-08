from pathlib import Path
import os

repo = Path.home() / 'ba5077'
weights = repo / 'models' / 'yolov8n.pt'
if not weights.is_file() or not weights.stat().st_size:
    raise FileNotFoundError(f'Missing weights: {weights}')
folder = repo / 'chapters' / 'ch39-yolo-training'
folder.mkdir(parents=True, exist_ok=True)
config = folder / 'ultralytics-config'
config.mkdir(exist_ok=True)
os.environ['YOLO_CONFIG_DIR'] = str(config)
os.chdir(folder)

from ultralytics import YOLO, settings
from ultralytics.utils import DATASETS_DIR
import torch
import ultralytics

settings.update({'datasets_dir': str(folder / 'datasets'), 'sync': False})
print('datasets folder:', DATASETS_DIR, flush=True)
if DATASETS_DIR.resolve() != (folder / 'datasets').resolve():
    raise RuntimeError(f'Datasets folder should be {folder / "datasets"}')
print('Ultralytics:', ultralytics.__version__, flush=True)
print('PyTorch:', torch.__version__, 'CUDA available:', torch.cuda.is_available(), flush=True)
model = YOLO(str(weights))
print('class count:', len(model.names), 'class 0:', model.names[0], flush=True)
model.train(data='coco8.yaml', epochs=1, imgsz=320, batch=1,
                      workers=0, device='cpu', amp=False, plots=False,
                      project=str(folder / 'runs'), name='coco8-one-epoch', exist_ok=True)
save_dir = Path(model.trainer.save_dir)
print('training directory:', save_dir, flush=True)
print('best weights exist:', (save_dir / 'weights' / 'best.pt').is_file(), flush=True)
print('last weights exist:', (save_dir / 'weights' / 'last.pt').is_file(), flush=True)
