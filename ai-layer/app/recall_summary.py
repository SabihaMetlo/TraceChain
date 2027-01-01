def summarise(batch_code, holders):
    boxes = sum(h["boxes"] for h in holders)
    cities = sorted({h["city"] for h in holders})
    waiting = [h["name"] for h in holders if not h["acknowledged"]]
    text = f"Recall of batch {batch_code}: {len(holders)} holder(s), {boxes} boxes"
    if cities:
        text += " in " + ", ".join(cities)
    text += "."
    if waiting:
        text += " Waiting for: " + ", ".join(waiting) + "."
    return text
