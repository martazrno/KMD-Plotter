import streamlit as st

def render_plot_controls():
    show_lines = st.checkbox("B and y lines")
    show_max_dist = st.checkbox("Max. distance")
    show_limit1_area = st.checkbox("Limit 1 area")
    show_limit2_area = st.checkbox("Limit 2 area")

    scatter_mode = st.radio("Scatter highlight",["None", "Limit 1 scatter", "Limit 2 scatter"])

    show_limit1_scatter = scatter_mode == "Limit 1 scatter"
    show_limit2_scatter = scatter_mode == "Limit 2 scatter"

    return {
        "show_lines": show_lines,
        "show_max_dist": show_max_dist,
        "show_limit1_area": show_limit1_area,
        "show_limit2_area": show_limit2_area,
        "show_limit1_scatter": show_limit1_scatter,
        "show_limit2_scatter": show_limit2_scatter}