def mae_calculator(y_ogs, y_predictions):
    if len(y_ogs) != len(y_predictions):
        raise ValueError("not the same nb of values in y_ogs and y_predictionss")

    n = len(y_ogs)
    if n == 0:
        return 0.0

    total = 0.0
    for i in range(n):
        a = y_ogs[i]
        b = y_predictions[i]
        diff = abs(a - b)
        total += diff

    return total / n



