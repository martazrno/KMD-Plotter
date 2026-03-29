import pandas as pd
import numpy as np
import plotly.graph_objects as go

from backend import load_excel
from geometry import convert_to_km_kmd, find_max_dist, parallel_lines_through_point, parallel_line_offset, points_in_parallelogram
from plotly_helpers import build_base_fig, apply_axis_limits
from search import add_search_matches
from overlays import add_lines, add_max_distance_points
from areas import add_limit1_areas, add_limit2_areas
from scatters import get_limit1_masks, get_limit2_masks, draw_limit1_scatter, draw_limit2_scatter


def plot_graph(file_all,konstant, show_lines=False, show_max_dist=False, show_limit1_area=False, show_limit2_area=False,
    show_limit1_scatter=False, show_limit2_scatter=False, search_queries=None):

    df_all = load_excel(file_all).rename(columns={"B ion": "Mass_b", "Y ion": "Mass_y"})

    for c in ["Mass", "Intensity", "Mass_b", "Mass_y"]:
        df_all[c] = pd.to_numeric(df_all[c], errors="coerce")

    df_all["KM"], df_all["KMD"] = convert_to_km_kmd(df_all, "Mass", konstant)
    df_all["KM_b"], df_all["KMD_b"] = convert_to_km_kmd(df_all, "Mass_b", konstant)
    df_all["KM_y"], df_all["KMD_y"] = convert_to_km_kmd(df_all, "Mass_y", konstant)

    x = df_all["KM"].to_numpy(dtype=float)
    y = df_all["KMD"].to_numpy(dtype=float)

    fig = build_base_fig(df_all)

    if show_limit1_scatter or show_limit2_scatter:
        fig.data[1].hoverinfo = "skip"   # base B
        fig.data[2].hoverinfo = "skip"   # base Y

    idx_b_min = df_all["KM_b"].idxmin()
    idx_b_max = df_all["KM_b"].idxmax()
    x1b = df_all.at[idx_b_min, "KM_b"]
    y1b = df_all.at[idx_b_min, "KMD_b"]
    x2b = df_all.at[idx_b_max, "KM_b"]
    y2b = df_all.at[idx_b_max, "KMD_b"]

    idx_y_min = df_all["KM_y"].idxmin()
    idx_y_max = df_all["KM_y"].idxmax()
    x1y = df_all.at[idx_y_min, "KM_y"]
    y1y = df_all.at[idx_y_min, "KMD_y"]
    x2y = df_all.at[idx_y_max, "KM_y"]
    y2y = df_all.at[idx_y_max, "KMD_y"]

    #-------------------------------------------Overlays----------------------------------------------------
    if show_lines:
        add_lines(fig, x1b, y1b, x2b, y2b, x1y, y1y, x2y, y2y)

    point_b, distance_b, _ = find_max_dist(df_all, "KM_b", "KMD_b")
    point_y, distance_y, _ = find_max_dist(df_all, "KM_y", "KMD_y")

    if show_max_dist:
        add_max_distance_points(fig, point_b, distance_b, point_y, distance_y)

    #--------------------------------------------Areas-------------------------------------------------------
    if show_limit1_area:
        add_limit1_areas(fig, x1b, y1b, x2b, y2b, point_b, x1y, y1y, x2y, y2y, point_y, parallel_lines_through_point)
    
    if show_limit2_area:
        add_limit2_areas(fig, x1b, y1b, x2b, y2b, x1y, y1y, x2y, y2y, parallel_line_offset)

    #-------------------------------------------Scatters-----------------------------------------------------
    mask_para_b, mask_para_y = get_limit1_masks(
        x, y,
        x1b, y1b, x2b, y2b, point_b,
        x1y, y1y, x2y, y2y, point_y,
        parallel_lines_through_point, points_in_parallelogram
    )

    mask_para2_b, mask_para2_y = get_limit2_masks(
        x, y,
        x1b, y1b, x2b, y2b,
        x1y, y1y, x2y, y2y,
        parallel_line_offset, points_in_parallelogram
    )

    line_b_coords = (x1b, y1b, x2b, y2b)
    line_y_coords = (x1y, y1y, x2y, y2y)

    if show_limit1_scatter:
        draw_limit1_scatter(fig, df_all, x, y, mask_para_b, mask_para_y, line_b_coords, line_y_coords)

    if show_limit2_scatter:
        draw_limit2_scatter(fig, df_all, x, y, mask_para2_b, mask_para2_y, line_b_coords, line_y_coords)

    #-------------------------------------------Search-----------------------------------------------------
    add_search_matches(fig, df_all, x, y, search_queries)

    #-------------------------------------------Export-----------------------------------------------------
    empty_mask = np.zeros(len(df_all), dtype=bool)

    export_data = {
        "df_all": df_all,
        "mask_para": mask_para_b if "mask_para_b" in locals() else empty_mask,
        "mask_para2": mask_para2_b if "mask_para2_b" in locals() else empty_mask,
        "mask_para_y": mask_para_y if "mask_para_y" in locals() else empty_mask,
        "mask_para2_y": mask_para2_y if "mask_para2_y" in locals() else empty_mask,
        "line_b_coords": line_b_coords,
        "line_y_coords": line_y_coords,
    }

    apply_axis_limits(fig, df_all)

    stats = {"total": len(x),
             "n_b_limit1": int(mask_para_b.sum()) if "mask_para_b" in locals() else 0,
             "n_y_limit1": int(mask_para_y.sum()) if "mask_para_y" in locals() else 0,
             "n_b_limit2": int(mask_para2_b.sum()) if "mask_para2_b" in locals() else 0,
             "n_y_limit2": int(mask_para2_y.sum()) if "mask_para2_y" in locals() else 0}

    return fig, stats, export_data