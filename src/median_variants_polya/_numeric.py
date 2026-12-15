def _mean_of_two_ints(left: int, right: int) -> float:
    # Halve before adding so the intermediate sum cannot overflow a float.
    return left / 2.0 + right / 2.0
