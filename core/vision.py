from dataclasses import dataclass
import cv2
import numpy as np
from config import ROOT, MATCH_THRESHOLD

@dataclass
class Match:
    name: str
    score: float
    box: tuple

class Templates:
    GROUPS = {'stage1': 'loading/stage_1/screens', 'progress': 'loading/stage_1/progress', 'stage2': 'loading/stage_2', 'room': 'room'}
    def __init__(self):
        self.groups = {}
        for key, folder in self.GROUPS.items():
            path = ROOT / 'templates' / folder
            path.mkdir(parents=True, exist_ok=True)
            self.groups[key] = []
            for f in sorted(path.iterdir()):
                if f.suffix.lower() not in ('.png', '.jpg', '.jpeg'):
                    continue
                img = cv2.imdecode(np.fromfile(str(f), dtype=np.uint8), cv2.IMREAD_COLOR)
                if img is not None and img.std(axis=(0,1)).max() > 1:
                    self.groups[key].append((f.name, img))
    def best(self, image, group, roi=None):
        x0,y0,x1,y1 = roi or (0,0,image.shape[1],image.shape[0])
        region = image[y0:y1,x0:x1]
        best = None
        for name, template in self.groups[group]:
            h,w = template.shape[:2]
            if h > region.shape[0] or w > region.shape[1]:
                continue
            _,score,_,(x,y) = cv2.minMaxLoc(cv2.matchTemplate(region, template, cv2.TM_CCOEFF_NORMED))
            if best is None or score > best.score:
                best = Match(name, score, (x+x0,y+y0,w,h))
        return best if best and best.score >= MATCH_THRESHOLD else None
