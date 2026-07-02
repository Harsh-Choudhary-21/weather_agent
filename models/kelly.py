def calculate_expected_value(probability: float, price: float) -> float:
    """Expected value for a binary outcome at market price."""
    return probability * (1 - price) - (1 - probability) * price


def kelly_fraction(probability: float, price: float) -> float:
    """Calculate the Kelly fraction for a binary market contract."""
    edge = probability - price
    if price <= 0 or price >= 1:
        return 0.0
    fraction = edge / (1 - price)
    return max(0.0, min(1.0, fraction))


def recommended_position_size(kelly: float, budget: float, max_exposure: float, min_size: float) -> float:
    """Recommend a position size based on Kelly and capital constraints."""
    if kelly <= 0:
        return 0.0
    target = budget * 0.01 * kelly
    position = min(max_exposure, target)
    return max(min_size, round(position, 2))
