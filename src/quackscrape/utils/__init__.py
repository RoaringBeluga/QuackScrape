import logging
import random

from .commandline import Config, search_parameters
from .driver import Driver

_JIGGLE_FACTOR = 0.25  # Delay "jiggle" variation

def jiggle(sec: int) -> float:
    return sec + random.uniform(-_JIGGLE_FACTOR, _JIGGLE_FACTOR) * sec  # Randomly change the delay a bit

logger = logging.getLogger(__name__)


__all__ = [
    "Config",
    "Driver",
    "jiggle",
    "search_parameters",
]
