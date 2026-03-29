import plotly.graph_objects as go

def add_limit1_areas(fig, x1b, y1b, x2b, y2b, point_b, x1y, y1y, x2y, y2y, point_y, parallel_lines_through_point):
    seg_plus_b, seg_minus_b, _ = parallel_lines_through_point(x1b, y1b, x2b, y2b, point_b[0], point_b[1])
    a1, b1, a2, b2 = seg_plus_b
    c1, d1, c2, d2 = seg_minus_b
    fig.add_trace(go.Scatter(
        x=[a1, a2, c2, c1, a1],
        y=[b1, b2, d2, d1, b1],
        fill="toself",
        mode="lines",
        line=dict(color="orange", dash="dot"),
        fillcolor="rgba(255,165,0,0.2)",
        showlegend=False,
        hoverinfo="skip",
    ))

    seg_plus_y, seg_minus_y, _ = parallel_lines_through_point(x1y, y1y, x2y, y2y, point_y[0], point_y[1])
    a1, b1, a2, b2 = seg_plus_y
    c1, d1, c2, d2 = seg_minus_y
    fig.add_trace(go.Scatter(
        x=[a1, a2, c2, c1, a1],
        y=[b1, b2, d2, d1, b1],
        fill="toself",
        mode="lines",
        line=dict(color="fuchsia", dash="dot"),
        fillcolor="rgba(255,0,255,0.15)",
        showlegend=False,
        hoverinfo="skip",
    ))

def add_limit2_areas(fig, x1b, y1b, x2b, y2b, x1y, y1y, x2y, y2y, parallel_line_offset):
    distance2 = 0.085

    seg_above_b = parallel_line_offset(x1b, y1b, x2b, y2b, distance2)
    seg_below_b = parallel_line_offset(x1b, y1b, x2b, y2b, -distance2)
    a1, b1, a2, b2 = seg_above_b
    c1, d1, c2, d2 = seg_below_b
    fig.add_trace(go.Scatter(
        x=[a1, a2, c2, c1, a1],
        y=[b1, b2, d2, d1, b1],
        fill="toself",
        mode="lines",
        line=dict(color="orange", dash="dot"),
        fillcolor="rgba(255,165,0,0.2)",
        showlegend=False,
        hoverinfo="skip",
    ))

    seg_above_y = parallel_line_offset(x1y, y1y, x2y, y2y, distance2)
    seg_below_y = parallel_line_offset(x1y, y1y, x2y, y2y, -distance2)
    a1, b1, a2, b2 = seg_above_y
    c1, d1, c2, d2 = seg_below_y
    fig.add_trace(go.Scatter(
        x=[a1, a2, c2, c1, a1],
        y=[b1, b2, d2, d1, b1],
        fill="toself",
        mode="lines",
        line=dict(color="fuchsia", dash="dot"),
        fillcolor="rgba(255,0,255,0.15)",
        showlegend=False,
        hoverinfo="skip",
    ))