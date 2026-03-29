import numpy as np
from geometry import point_line_distance

HOVER_ALL = (
    "KM: %{customdata[0]:.4f}<br>"
    "KMD: %{customdata[1]:.4f}<br>"
    "Mass: %{customdata[2]:.4f}<br>"
    "Intensity: %{customdata[3]:.0f}"
    "<extra></extra>"
)

HOVER_B = HOVER_ALL
HOVER_Y = HOVER_ALL

HOVER_WITH_DISTANCE = (
    "KM: %{customdata[0]:.4f}<br>"
    "KMD: %{customdata[1]:.4f}<br>"
    "Mass: %{customdata[2]:.4f}<br>"
    "Intensity: %{customdata[3]:.0f}<br>"
    "Distance: %{customdata[4]:.4f}"
    "<extra></extra>"
)

def customdata_all(df):
    return np.column_stack([
        df["KM"].to_numpy(float),
        df["KMD"].to_numpy(float),
        df["Mass"].to_numpy(float),
        df["Intensity"].to_numpy(float),
    ])

def customdata_b(df):
    return np.column_stack([
        df["KM_b"].to_numpy(float),
        df["KMD_b"].to_numpy(float),
        df["Mass_b"].to_numpy(float),
        df["Intensity"].to_numpy(float),
    ])

def customdata_y(df):
    return np.column_stack([
        df["KM_y"].to_numpy(float),
        df["KMD_y"].to_numpy(float),
        df["Mass_y"].to_numpy(float),
        df["Intensity"].to_numpy(float),
    ])

def customdata_with_distance(x_vals, y_vals, mass_vals, intensity_vals, line_coords):
    x1, y1, x2, y2 = line_coords

    distances = [
        point_line_distance(px, py, x1, y1, x2, y2)
        for px, py in zip(x_vals, y_vals)
    ]

    return np.column_stack([
        x_vals,
        y_vals,
        mass_vals,
        intensity_vals,
        distances,
    ])