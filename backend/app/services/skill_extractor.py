from typing import List, Set
import re
from pathlib import Path

_SKILL_SET: Set[str] = set()

def load_skill_seed(path: str) -> None:
    global _SKILL_SET
    txt = Path(path).read_text(encoding="utf-8")
    skills = [line.strip().lower() for line in txt.splitlines() if line.strip()]
    _SKILL_SET = set(skills)

def extract_skills(text: str) -> List[str]:
    if not _SKILL_SET:
        return []

    t = " " + re.sub(r"\s+", " ", text.lower()) + " "
    found = []
    # naive phrase match; works well with a strong skills list
    for s in _SKILL_SET:
        if f" {s} " in t:
            found.append(s)
    return sorted(set(found))