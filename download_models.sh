#!/usr/bin/env bash
set -e
python3 - <<'PY'
from pathlib import Path
p=Path('models')
p.mkdir(exist_ok=True)
from urllib.request import urlretrieve
print('Downloading YOLOv8n.pt (small)')
url='https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt'
urlretrieve(url, p/'yolov8n.pt')
print('Done')
PY

echo "Wrote models/yolov8n.pt"
