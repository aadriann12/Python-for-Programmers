def most_frequent(events):
    from collections import Counter

    pairs = Counter(events).most_common(1)
    return pairs[0][0] if pairs else None
