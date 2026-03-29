import csv
import io
from geometry import point_line_distance

def build_group_rows(df_all, mask, line_coords):
    x1, y1, x2, y2 = line_coords

    rows = []
    subset = df_all.loc[mask, ["KM", "KMD"]]

    for _, row in subset.iterrows():
        km = row["KM"]
        kmd = row["KMD"]
        distance = point_line_distance(km, kmd, x1, y1, x2, y2)
        rows.append([f"{km:.4f}", f"{kmd:.4f}", f"{distance:.4f}"])

    return rows


def pad_rows(rows, target_len, width=3):
    rows = [list(r) for r in rows]

    while len(rows) < target_len:
        rows.append([""] * width)

    return rows


def build_scatter_csv(df_all, mask_para, mask_para2, mask_para_y, mask_para2_y, line_b_coords, line_y_coords):
    limit1_y = build_group_rows(df_all, mask_para_y, line_y_coords)
    limit1_b = build_group_rows(df_all, mask_para, line_b_coords)
    limit2_y = build_group_rows(df_all, mask_para2_y, line_y_coords)
    limit2_b = build_group_rows(df_all, mask_para2, line_b_coords)

    header1 = ["Limit 1", "", "", "", "", "", "", "", "Limit 2", "", "", "", "", "", "", ""]
    header2 = ["y", "", "", "", "b", "", "", "", "y", "", "", "", "b", "", "", ""]
    header3 = ["km", "kmd", "distance", "", "km", "kmd", "distance", "", "km", "kmd", "distance", "", "km", "kmd", "distance", ""]

    max_len = max(len(limit1_y), len(limit1_b), len(limit2_y), len(limit2_b), 1)

    limit1_y = pad_rows(limit1_y, max_len)
    limit1_b = pad_rows(limit1_b, max_len)
    limit2_y = pad_rows(limit2_y, max_len)
    limit2_b = pad_rows(limit2_b, max_len)

    buffer = io.StringIO()
    writer = csv.writer(buffer)

    writer.writerow(header1)
    writer.writerow(header2)
    writer.writerow(header3)

    for r1, r2, r3, r4 in zip(limit1_y, limit1_b, limit2_y, limit2_b):
        writer.writerow(r1 + [""] + r2 + [""] + r3 + [""] + r4 + [""])

    return buffer.getvalue()