import hashlib
import json
from pathlib import Path
from typing import Dict, Tuple

def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            h.update(chunk)
    return h.hexdigest()

def create_baseline(directory: Path) -> Dict[str, str]:
    baseline = {}
    for p in directory.rglob('*'):
        if p.is_file():
            baseline[str(p)] = file_hash(p)
    return baseline

def compare_baseline(baseline: Dict[str, str], directory: Path) -> Dict[str, list]:
    current = {}
    for p in directory.rglob('*'):
        if p.is_file():
            current[str(p)] = file_hash(p)
    added = [p for p in current if p not in baseline]
    deleted = [p for p in baseline if p not in current]
    modified = [p for p in current if p in baseline and current[p] != baseline[p]]
    return {'added': added, 'deleted': deleted, 'modified': modified}

def save_baseline(baseline: Dict[str, str], path: Path):
    with path.open('w') as f:
        json.dump(baseline, f, indent=2)

def load_baseline(path: Path) -> Dict[str, str]:
    with path.open('r') as f:
        return json.load(f)
