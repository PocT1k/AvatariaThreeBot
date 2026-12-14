import os
import logging
from pathlib import Path

from config import BROWSER_PROFILE


def choose_browser():
    """Найти установленный Chrome Beta или Chrome."""

    roots = [
        Path(os.environ[key])
        for key in (
            'LOCALAPPDATA',
            'PROGRAMFILES',
            'PROGRAMFILES(X86)'
        )
        if os.environ.get(key)
    ]

    browsers = [
        ('chrome-beta', 'Chrome Beta'),
        ('chrome', 'Chrome')
    ]

    for name, folder in browsers:
        for root in roots:
            path = root / 'Google' / folder / 'Application' / 'chrome.exe'

            if path.is_file():
                logging.info(f'Найден браузер: {name}')
                logging.info(f'Путь: {path}')
                return name, path

    raise RuntimeError(
        'Chrome Beta и обычный Chrome не найдены'
    )


def choose_profile():
    """Получить или создать постоянный профиль браузера."""

    if BROWSER_PROFILE.exists():
        logging.info('Используем существующий профиль')
    else:
        logging.info('Создаём новый профиль браузера')

    BROWSER_PROFILE.mkdir(
        parents=True,
        exist_ok=True
    )

    logging.info(f'Путь к профилю: {BROWSER_PROFILE}')

    return BROWSER_PROFILE