import logging
from config import ROOT

def setup():
    (ROOT / 'logs').mkdir(exist_ok=True)
    logging.basicConfig(level=logging.INFO, format='%(asctime)s | %(levelname)s | %(message)s', handlers=[logging.FileHandler(ROOT / 'logs' / 'bot.log', encoding='utf-8'), logging.StreamHandler()])
