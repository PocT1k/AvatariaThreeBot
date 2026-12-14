import cv2
import numpy as np
from config import ROOT

def capture(page):
    return cv2.imdecode(np.frombuffer(page.screenshot(timeout=15000, scale='css'), dtype=np.uint8), cv2.IMREAD_COLOR)

def save(image, name):
    path = ROOT / 'screenshots' / name
    path.parent.mkdir(exist_ok=True)
    ok, encoded = cv2.imencode('.png', image)
    if not ok:
        raise RuntimeError('Cannot encode screenshot')
    encoded.tofile(str(path))
    return path
