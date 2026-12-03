"""Проверка связи перед занятием. Дополни программу по заданию 1."""

from pathlib import Path

import requests

BASE_URL = "https://api-lessons-sidorenkoai.msk1.amvera.tech"
key_file = Path(__file__).with_name("key.txt")
if not key_file.exists():
    raise SystemExit("Скопируй key.txt из урока 6 в папку этой программы.")
session = requests.Session()
session.headers["X-API-Key"] = key_file.read_text(encoding="utf-8").strip()

response = session.get(BASE_URL + "/rover/scan", timeout=10)
response.raise_for_status()
scan = response.json()
print("Ровер на связи", (scan["x"], scan["y"]))
# Выведи режим и имя мира из вложенного словаря world.
