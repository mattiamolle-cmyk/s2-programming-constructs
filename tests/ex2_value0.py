def mean_positive(values):
    positives = [v for v in values if v is not None and v > 0]
    assert len(positives) > 0, "no positive values in input"
    return sum(positives) / len(positives)

print("Normale:", mean_positive([1, -2, 3, 4]))
print("Con None:", mean_positive([1, None, 3]))
print("Solo negativi:", mean_positive([-1, -2, -3]))
