import plotly.graph_objects as go

def add_lines(fig, x1b, y1b, x2b, y2b, x1y, y1y, x2y, y2y):
    fig.add_trace(go.Scattergl(
        x=[x1b, x2b],
        y=[y1b, y2b],
        mode="lines",
        line=dict(color="orange"),
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scattergl(
        x=[x1y, x2y],
        y=[y1y, y2y],
        mode="lines",
        line=dict(color="fuchsia"),
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter(
        x=[(x1b + x2b) / 2],
        y=[(y1b + y2b) / 2],
        mode="text",
        text=["b"],
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter(
        x=[(x1y + x2y) / 2],
        y=[(y1y + y2y) / 2],
        mode="text",
        text=["y"],
        showlegend=False,
        hoverinfo="skip",
    ))


def add_max_distance_points(fig, point_b, distance_b, point_y, distance_y):
    fig.add_trace(go.Scattergl(
        x=[point_b[0]],
        y=[point_b[1]],
        mode="markers",
        marker=dict(size=3, color="black"),
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scattergl(
        x=[point_y[0]],
        y=[point_y[1]],
        mode="markers",
        marker=dict(size=3, color="black"),
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter(
        x=[point_b[0]],
        y=[point_b[1]],
        mode="text",
        text=[f"max dist b: {distance_b:.4f}"],
        textposition="top center",
        showlegend=False,
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter(
        x=[point_y[0]],
        y=[point_y[1]],
        mode="text",
        text=[f"max dist y: {distance_y:.4f}"],
        textposition="top center",
        showlegend=False,
        hoverinfo="skip",
    ))