import sys
from pathlib import Path

PROFILE_CHOICE = 1  # Временно для совместимости со старым кодом

ROOT = (
    Path(sys.executable).resolve().parent
    if getattr(sys, 'frozen', False)
    else Path(__file__).resolve().parent
)

# Браузер
GAME_URL = 'https://vk.ru/games/avatariya'  # Адрес игры
BROWSER_PROFILE = ROOT / 'browser_profiles' / 'default'  # Профиль бота
HEADLESS = True  # Запуск браузера без видимого окна
KEEP_OPEN = True  # Не закрывать браузер после загрузки игры

# Таймеры
CHECK_INTERVAL = 5  # Интервал проверок при загрузке, сек.
LOADING_TIMEOUT = 300  # Максимальное время загрузки, сек.

# Компьютерное зрение
MATCH_THRESHOLD = 0.88  # Минимальное сходство с шаблоном
READY_CONFIRMATIONS = 2  # Число подтверждений успешной загрузки

VIEWPORT = {
    'width': 1920,  # Ширина виртуального окна
    'height': 1080  # Высота виртуального окна
}

# Скриншоты
SAVE_SCREENSHOTS = False  # Сохранять обычные скриншоты на диск
SAVE_ERROR_SCREENSHOTS = True  # Сохранять скриншоты при ошибках
SAVE_READY_SCREENSHOT = False  # Сохранять скриншот успешной загрузки

# Логирование
LOG_TO_CONSOLE = True  # Выводить логи в консоль
LOG_TO_FILE = True  # Записывать логи в файл
LOG_BATCH = True  # Записывать шаги одной проверки одним блоком
LOG_MAX_SIZE_MB = 10  # Максимальный размер одного лог-файла
LOG_BACKUP_COUNT = 3  # Количество архивных лог-файлов