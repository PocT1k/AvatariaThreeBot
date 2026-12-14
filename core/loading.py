import logging
import time
from config import CHECK_INTERVAL, LOADING_TIMEOUT, READY_CONFIRMATIONS
from core.screen import capture, save

def classify(image, templates):
    stage2 = templates.best(image, 'stage2')
    stage1 = templates.best(image, 'stage1')
    if stage2 and (not stage1 or stage2.score >= stage1.score):
        return 'STAGE_2', stage2.name
    if stage1:
        # Search progress templates in lower half of page only.
        h,w = image.shape[:2]
        progress = templates.best(image, 'progress', (0,h//2,w,h))
        return 'STAGE_1', f'{stage1.name}; progress={progress.name if progress else "unknown"}'
    room = templates.best(image, 'room')
    if room:
        return 'READY', room.name
    return 'UNKNOWN', 'no confirmed loading or ready template'

def wait_for_loading(page, templates):
    started = time.monotonic()
    streak = 0
    while time.monotonic() - started < LOADING_TIMEOUT:
        image = capture(page)
        state, detail = classify(image, templates)
        logging.info('%s | %s', state, detail)
        save(image, 'latest.png')
        streak = streak + 1 if state == 'READY' else 0
        if streak >= READY_CONFIRMATIONS:
            save(image, 'ready.png')
            return True
        time.sleep(CHECK_INTERVAL)
    logging.warning('Loading timeout: ready state not confirmed; inspect screenshots/latest.png')
    return False
