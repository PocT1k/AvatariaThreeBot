from urllib.parse import urlsplit
from config import GAME_URL, VIEWPORT

def is_game_url(url):
    p = urlsplit(url)
    return p.scheme == 'https' and p.hostname in ('vk.ru', 'www.vk.ru') and p.path.rstrip('/') == '/games/avatariya'

def launch(p, executable, profile, headless):
    return p.chromium.launch_persistent_context(str(profile), executable_path=str(executable), headless=headless, viewport=VIEWPORT, device_scale_factor=1)

def ensure_game_tab(context):
    for page in context.pages:
        if is_game_url(page.url):
            return page
    page = next((p for p in context.pages if p.url == 'about:blank'), None) or context.new_page()
    page.goto(GAME_URL, wait_until='domcontentloaded', timeout=60000)
    return page
