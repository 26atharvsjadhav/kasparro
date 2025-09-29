# src/confidence.py
import math
import numpy as np

def combine_scores(p_value=None, sample_size=None, ci_width=None):
    """
    Combine statistical signals into a single confidence in [0,1].
    Lower p_value -> higher confidence. Larger sample -> higher confidence.
    Narrower CI -> higher confidence.
    """
    score = 0.5
    if p_value is not None:
        p = min(max(p_value, 1e-12), 1.0)
        score += (0.5 * (1 - math.log10(p+1e-12) / 12))  # heuristic
    if sample_size is not None:
        score += 0.2 * (1 - math.exp(-sample_size/100.0))
    if ci_width is not None:
        # smaller width should increase confidence
        score += 0.3 * (1 - min(ci_width/ (ci_width+1), 1))
    # normalize
    return min(1.0, max(0.0, score/1.5))
