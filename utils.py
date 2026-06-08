def clean_text(tag):
    if tag:
        return tag.get_text(strip=True)
    return "No Content"