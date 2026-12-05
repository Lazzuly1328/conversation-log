import json

def search(notes, keyword):
    new_notes = []
    for n in notes:
        if keyword in n:
            new_notes.append(n)
    return new_notes

def restore():
    try:
        with open("memory.json", "r", encoding="utf-8") as source:
            return json.load(source)
    except FileNotFoundError:
        return {"記録": []}

def save(state):
    with open("memory.json", "w", encoding="utf-8") as target:
        json.dump(state, target, ensure_ascii=False, indent=2)