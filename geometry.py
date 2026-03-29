import numpy as np
import pandas as pd

def convert_to_km_kmd(df: pd.DataFrame, column_name: str, konstant: float):
    mass = df[column_name].to_numpy(dtype=float)
    km = mass * konstant
    kmd = -(km - np.rint(km))
    return km, kmd

def find_max_dist(df: pd.DataFrame, KM_col: str, KMD_col: str):

    x = df[KM_col].to_numpy(dtype=float)
    y = df[KMD_col].to_numpy(dtype=float)

    mask = np.isfinite(x) & np.isfinite(y)
    if mask.sum() < 2:
        raise ValueError(f"Not enough valid points in {KM_col}/{KMD_col} to define a line.")

    # endpoints based on min/max KM 
    idx_valid = np.flatnonzero(mask)
    i1 = idx_valid[np.argmin(x[mask])]
    i2 = idx_valid[np.argmax(x[mask])]

    x1, y1 = x[i1], y[i1]
    x2, y2 = x[i2], y[i2]

    den = np.hypot(y2 - y1, x2 - x1)
    if den == 0:
        raise ValueError("Line endpoints are identical; cannot compute distances.")

    dist = np.abs((y2 - y1) * x[mask] - (x2 - x1) * y[mask] + (x2 * y1 - y2 * x1)) / den

    j = int(np.argmax(dist))
    x_far = float(x[mask][j])
    y_far = float(y[mask][j])
    max_dist = float(dist[j])

    return (x_far, y_far), max_dist, (x1, y1, x2, y2)


def parallel_line_offset(x1, y1, x2, y2, d):

    dx, dy = x2 - x1, y2 - y1
    L = np.hypot(dx, dy)
    if L == 0:
        raise ValueError("Base line has zero length.")
    nx, ny = dy / L, -dx / L  # unit normal
    return (x1 + d * nx, y1 + d * ny, x2 + d * nx, y2 + d * ny)


def parallel_lines_through_point(x1, y1, x2, y2, px, py):
    dx, dy = x2 - x1, y2 - y1
    L = np.hypot(dx, dy)
    if L == 0:
        raise ValueError("Base line has zero length.")
    nx, ny = dy / L, -dx / L
    d = (px - x1) * nx + (py - y1) * ny
    seg_plus  = (x1 + d * nx, y1 + d * ny, x2 + d * nx, y2 + d * ny)
    seg_minus = (x1 - d * nx, y1 - d * ny, x2 - d * nx, y2 - d * ny)
    return seg_plus, seg_minus, abs(d)

def points_in_parallelogram(x, y, base_seg, seg1, seg2, eps=1e-12):
    
    x0, y0, x1, y1 = base_seg
    dx, dy = (x1 - x0), (y1 - y0)
    denom = dx*dx + dy*dy
    if denom < eps:
        raise ValueError("Base segment has zero length.")

    # condition (2): projection parameter t in [0,1]
    t = ((x - x0)*dx + (y - y0)*dy) / denom
    within_length = (t >= -eps) & (t <= 1.0 + eps)

    # condition (1): between the two parallel lines 
    xa, ya, xb, yb = seg1
    a = (ya - yb)
    b = (xb - xa)
    c1 = (xa * yb - xb * ya)

    xc, yc, xd, yd = seg2
    c2 = (xc * yd - xd * yc)

    s1 = a * x + b * y + c1
    s2 = a * x + b * y + c2
    between_lines = (s1 == 0) | (s2 == 0) | ((s1 > 0) & (s2 < 0)) | ((s1 < 0) & (s2 > 0))

    return within_length & between_lines

def point_line_distance(px, py, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    denom = np.hypot(dx, dy)

    if denom == 0:
        return np.nan

    return abs(dy * px - dx * py + x2 * y1 - y2 * x1) / denom