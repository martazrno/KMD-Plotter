import plotly.graph_objects as go
from hover import HOVER_WITH_DISTANCE, customdata_with_distance

def get_limit1_masks(
    x, y,
    x1b, y1b, x2b, y2b, point_b,
    x1y, y1y, x2y, y2y, point_y,
    parallel_lines_through_point,
    points_in_parallelogram,
):
    seg_plus_b, seg_minus_b, _ = parallel_lines_through_point(x1b, y1b, x2b, y2b, point_b[0], point_b[1])
    base_b = (x1b, y1b, x2b, y2b)
    mask_para_b = points_in_parallelogram(x, y, base_b, seg_plus_b, seg_minus_b)

    seg_plus_y, seg_minus_y, _ = parallel_lines_through_point(x1y, y1y, x2y, y2y, point_y[0], point_y[1])
    base_y = (x1y, y1y, x2y, y2y)
    mask_para_y = points_in_parallelogram(x, y, base_y, seg_plus_y, seg_minus_y)

    return mask_para_b, mask_para_y


def get_limit2_masks(
    x, y,
    x1b, y1b, x2b, y2b,
    x1y, y1y, x2y, y2y,
    parallel_line_offset,
    points_in_parallelogram,
):
    distance2 = 0.085

    seg_above_b = parallel_line_offset(x1b, y1b, x2b, y2b, distance2)
    seg_below_b = parallel_line_offset(x1b, y1b, x2b, y2b, -distance2)
    base_b = (x1b, y1b, x2b, y2b)
    mask_para2_b = points_in_parallelogram(x, y, base_b, seg_above_b, seg_below_b)

    seg_above_y = parallel_line_offset(x1y, y1y, x2y, y2y, distance2)
    seg_below_y = parallel_line_offset(x1y, y1y, x2y, y2y, -distance2)
    base_y = (x1y, y1y, x2y, y2y)
    mask_para2_y = points_in_parallelogram(x, y, base_y, seg_above_y, seg_below_y)

    return mask_para2_b, mask_para2_y


def draw_limit1_scatter(fig, df_all, x, y, mask_para_b, mask_para_y, line_b_coords, line_y_coords):
    fig.add_trace(go.Scatter(
        x=x[mask_para_b],
        y=y[mask_para_b],
        mode="markers",
        marker=dict(size=5, color="orange"),
        name="Limit 1 B",
        customdata=customdata_with_distance(
            x[mask_para_b],
            y[mask_para_b],
            df_all.loc[mask_para_b, "Mass"].to_numpy(float),
            df_all.loc[mask_para_b, "Intensity"].to_numpy(float),
            line_b_coords,
        ),
        hovertemplate=HOVER_WITH_DISTANCE,
    ))

    fig.add_trace(go.Scatter(
        x=x[mask_para_y],
        y=y[mask_para_y],
        mode="markers",
        marker=dict(size=5, color="fuchsia"),
        name="Limit 1 Y",
        customdata=customdata_with_distance(
            x[mask_para_y],
            y[mask_para_y],
            df_all.loc[mask_para_y, "Mass"].to_numpy(float),
            df_all.loc[mask_para_y, "Intensity"].to_numpy(float),
            line_y_coords,
        ),
        hovertemplate=HOVER_WITH_DISTANCE,
    ))


def draw_limit2_scatter(fig, df_all, x, y, mask_para2_b, mask_para2_y, line_b_coords, line_y_coords):
    fig.add_trace(go.Scatter(
        x=x[mask_para2_b],
        y=y[mask_para2_b],
        mode="markers",
        marker=dict(size=5, color="orange"),
        name="Limit 2 B",
        customdata=customdata_with_distance(
            x[mask_para2_b],
            y[mask_para2_b],
            df_all.loc[mask_para2_b, "Mass"].to_numpy(float),
            df_all.loc[mask_para2_b, "Intensity"].to_numpy(float),
            line_b_coords,
        ),
        hovertemplate=HOVER_WITH_DISTANCE,
    ))

    fig.add_trace(go.Scatter(
        x=x[mask_para2_y],
        y=y[mask_para2_y],
        mode="markers",
        marker=dict(size=5, color="fuchsia"),
        name="Limit 2 Y",
        customdata=customdata_with_distance(
            x[mask_para2_y],
            y[mask_para2_y],
            df_all.loc[mask_para2_y, "Mass"].to_numpy(float),
            df_all.loc[mask_para2_y, "Intensity"].to_numpy(float),
            line_y_coords,
        ),
        hovertemplate=HOVER_WITH_DISTANCE,
    ))