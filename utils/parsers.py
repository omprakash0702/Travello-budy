import re

def extract_outskirts_km(interests):
    for text in interests:
        match = re.search(r"(\d+)\s*km", text.lower())
        if match:
            return int(match.group(1))
    return None
