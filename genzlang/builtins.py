"""
Built-in functions for Gen Z Lang
"""

import time
import random


def glow_up(x):
    """Convert to int (glow up = improve/enhance)"""
    try:
        if isinstance(x, str):
            return int(x)
        return int(x)
    except (ValueError, TypeError):
        raise ValueError(f"Can't glow up {x} to int, that ain't it")


def vibe_shift(x):
    """Convert to string (vibe shift = change)"""
    return str(x)


def energy(x):
    """Convert to float (energy = power level)"""
    try:
        if isinstance(x, str):
            return float(x)
        return float(x)
    except (ValueError, TypeError):
        raise ValueError(f"Can't get energy from {x}, that's mid")


def slay_time():
    """Get current timestamp"""
    return int(time.time())


def random_vibe():
    """Random number 0-1"""
    return random.random()


def ick(x):
    """Length of string/list"""
    try:
        return len(x)
    except TypeError:
        raise TypeError(f"Can't get ick of {type(x).__name__}, bestie")


# Built-in functions dictionary
BUILTINS = {
    'glow_up': glow_up,
    'vibe_shift': vibe_shift,
    'energy': energy,
    'slay_time': slay_time,
    'random_vibe': random_vibe,
    'ick': ick,
}
