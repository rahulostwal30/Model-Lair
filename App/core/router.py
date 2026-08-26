import random
from core.config import CHALLENGER_TRAFFIC_PERCENT


def choose_model() -> str:
    """10% Challenger, 90% Champion split."""
    if random.random() < CHALLENGER_TRAFFIC_PERCENT:
        return "challenger"
    return "champion"