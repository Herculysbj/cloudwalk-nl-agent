import re

def parse_question(question: str) -> dict:
    q = question.lower()

    metric = "tpv"
    if "average ticket" in q or "avg ticket" in q:
        metric = "average_ticket"

    dimensions = []
    for dim in ["product", "entity", "payment_method", "price_tier", "anticipation_method", "installments"]:
        if dim.replace("_", " ") in q:
            dimensions.append(dim)

    time = None
    if "weekday" in q:
        time = "weekday"

    return {
        "metric": metric,
        "dimensions": dimensions,
        "time": time
    }