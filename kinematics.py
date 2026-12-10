import math


def get_dist(p1, p2):
    """Calculates 2D/3D Euclidean distance between two MediaPipe hand landmarks."""
    dz = getattr(p1, "z", 0.0) - getattr(p2, "z", 0.0)
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 + (dz * 0.5) ** 2)


def get_dist_2d(p1, p2):
    """Calculates image-plane 2D distance (immune to monocular depth jitter during pinches)."""
    return math.hypot(p1.x - p2.x, p1.y - p2.y)


def get_palm_size(lm):
    """
    Measures dynamic palm scale (Wrist [0] to Middle Finger MCP Knuckle [9]).
    Automatically adapts thresholds whether the hand is close to or far from the webcam.
    """
    return max(get_dist(lm[0], lm[9]), 1e-5)


def get_palm_size_2d(lm):
    """Measures 2D image-plane palm scale for stable pinch thresholding."""
    return max(get_dist_2d(lm[0], lm[9]), 1e-5)


def map_to_screen(val, in_min, in_max, out_max):
    """Maps ergonomic inner camera box coordinates linearly to full monitor resolution."""
    clamped = max(in_min, min(in_max, val))
    return (clamped - in_min) * out_max / max(in_max - in_min, 1)


def get_fingers(lm):
    """
    Orientation-independent 5-finger state detector: [Thumb, Index, Middle, Ring, Pinky].
    Uses wrist-to-tip vs. wrist-to-knuckle radial ratios so it works cleanly at any hand tilt.
    """
    wrist = lm[0]
    palm = get_palm_size(lm)

    # Thumb extension check against Index MCP [5] and Pinky MCP [17]
    thumb_open = (
        get_dist(lm[4], lm[5]) > get_dist(lm[3], lm[5]) * 1.25
        and get_dist(lm[4], lm[17]) > get_dist(lm[2], lm[17]) * 1.18
        and get_dist(lm[4], lm[5]) > palm * 0.45
    )

    fingers = [1 if thumb_open else 0]

    # Index [8 vs 6], Middle [12 vs 10], Ring [16 vs 14], Pinky [20 vs 18]
    for tip_idx, pip_idx in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        is_extended = get_dist(lm[tip_idx], wrist) > get_dist(lm[pip_idx], wrist) * 1.22
        fingers.append(1 if is_extended else 0)

    return fingers

