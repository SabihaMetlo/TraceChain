from sklearn.ensemble import IsolationForest


def find_anomalies(readings, min_c, max_c):
    """Positions of readings that are out of range, or unusual but in range."""
    out_of_range = [i for i, t in enumerate(readings) if t < min_c or t > max_c]
    unusual = []
    if len(readings) >= 20:
        model = IsolationForest(contamination=0.02, random_state=42)
        labels = model.fit_predict([[t] for t in readings])
        unusual = [i for i, label in enumerate(labels)
                   if label == -1 and i not in out_of_range]
    return {"outOfRange": out_of_range, "unusual": unusual}
