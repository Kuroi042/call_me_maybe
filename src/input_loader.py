import json
from pathlib import Path

def load_json(path: str):
    # Locate the directory containing input_loader.py (e.g., .../callmemaybe/src)
    script_dir = Path(__file__).resolve().parent
    
    # Build and resolve the full path safely
    target_path = Path(path)
    if not target_path.is_absolute():
        target_path = (script_dir / target_path).resolve()
        
    with open(target_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data