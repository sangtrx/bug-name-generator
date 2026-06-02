from __future__ import annotations

import random

from .data import ADJECTIVES, CREATURES, ISSUES


def generate_name(rng: random.Random) -> str:
    adj = rng.choice(ADJECTIVES)
    creature = rng.choice(CREATURES)
    issue = rng.choice(ISSUES)
    return f"The {adj} {creature} of {issue}"
