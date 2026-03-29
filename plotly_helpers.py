import numpy as np
import plotly.graph_objects as go
from hover import HOVER_ALL, HOVER_B, HOVER_Y, customdata_all, customdata_b, customdata_y
from geometry import point_line_distance

HOVER_WITH_DISTANCE = (
    "KM: %{customdata[0]:.4f}<br>"
    "KMD: %{customdata[1]:.4f}<br>"
    "Mass: %{customdata[2]:.4f}<br>"
    "Intensity: %{customdata[3]:.0f}<br>"
    "Distance: %{customdata[4]:.4f}"
    "<extra></extra>"
)

def build_base_fig(df):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["KM"],
        y=df["KMD"],
        mode="markers",
        marker=dict(size=3, color="lightblue"),
        name="All",
        customdata=customdata_all(df),
        hovertemplate=HOVER_ALL,
    ))

    fig.add_trace(go.Scatter(
        x=df["KM_b"],
        y=df["KMD_b"],
        mode="markers",
        marker=dict(size=5, color="orange"),
        name="B",
        customdata=customdata_b(df),
        hovertemplate=HOVER_B,
    ))

    fig.add_trace(go.Scatter(
        x=df["KM_y"],
        y=df["KMD_y"],
        mode="markers",
        marker=dict(size=5, color="fuchsia"),
        name="Y",
        customdata=customdata_y(df),
        hovertemplate=HOVER_Y,
    ))

    return fig


def apply_axis_limits(fig, df):
    km_all = np.concatenate([
        df["KM"].to_numpy(float),
        df["KM_b"].to_numpy(float),
        df["KM_y"].to_numpy(float)])
    kmd_all = np.concatenate([
        df["KMD"].to_numpy(float),
        df["KMD_b"].to_numpy(float),
        df["KMD_y"].to_numpy(float)])

    km_all = km_all[np.isfinite(km_all)]
    kmd_all = kmd_all[np.isfinite(kmd_all)]

    if km_all.size and kmd_all.size:
        max_km = float(np.max(km_all))
        min_kmd = float(np.min(kmd_all))
        max_kmd = float(np.max(kmd_all))

        fig.update_layout(
            title="KM/KMD plot",
            xaxis_title="KM",
            yaxis_title="KMD",
            xaxis=dict(range=[0, max_km + 100], dtick=200),
            yaxis=dict(range=[min_kmd - 0.1, max_kmd + 0.1]),
            height=600,
            width=900,
            margin=dict(l=70, r=120, t=60, b=60))

    return fig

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