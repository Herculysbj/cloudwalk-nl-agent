def check_drop(current, avg, threshold=0.15):
    drop = (current - avg) / avg
    if drop < -threshold:
        return True, drop
    return False, drop