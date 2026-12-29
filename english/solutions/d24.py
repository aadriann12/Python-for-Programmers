def summary(values):
    from statistics import mean, median

    if not values:
        return None
    return mean(values), median(values)
