def is_isogram(string):
    seen = ""
    for ch in string.lower():
        if ch in " -":
            continue
        if ch in seen:
            return False
        seen += ch
    return True