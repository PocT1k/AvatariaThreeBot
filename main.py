import argparse
import logging
import time
from playwright.sync_api import sync_playwright
from config import HEADLESS, KEEP_OPEN
from core.profiles import choose_browser, choose_profile
from core.browser import launch, ensure_game_tab
from core.vision import Templates
from core.loading import wait_for_loading
from core.logger import setup

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--setup', action='store_true', help='visible first login / profile setup')
    args = parser.parse_args()
    setup()
    channel, executable = choose_browser()
    profile = choose_profile(channel)
    with sync_playwright() as p:
        context = launch(p, executable, profile, HEADLESS and not args.setup)
        try:
            page = ensure_game_tab(context)
            if args.setup:
                input('Log in to VK and open the game, then press Enter to save profile: ')
                return
            templates = Templates()
            for name, items in templates.groups.items():
                logging.info('Templates %s: %d', name, len(items))
            ready = wait_for_loading(page, templates)
            logging.info('Result: %s', 'READY' if ready else 'NOT CONFIRMED')
            if KEEP_OPEN:
                logging.info('Browser remains open in background; Ctrl+C to stop')
                while not page.is_closed():
                    time.sleep(1)
        finally:
            context.close()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
    except Exception:
        logging.exception('Fatal error')
        raise
