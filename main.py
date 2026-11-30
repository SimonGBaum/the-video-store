import os
import shutil
from classes.store import Store

SAVE_DIR = "./data/save"
os.makedirs(SAVE_DIR, exist_ok=True)
for file_name in ("customers.csv", "videos.csv"):
    if not os.path.exists(f"{SAVE_DIR}/{file_name}"):
        shutil.copy(f"./data/{file_name}", f"{SAVE_DIR}/{file_name}")

cp_store = Store("Code Platoon Video", f"{SAVE_DIR}/customers.csv", f"{SAVE_DIR}/videos.csv")

try:
    print(cp_store.run_store())
finally:
    cp_store.save_data()   # runs on option 6 and also on Ctrl+C
