import streamlit as st
from pathlib import Path
import tempfile
from graph import plot_graph
from export import build_scatter_csv

st.set_page_config(layout="wide")

st.markdown("""
    <style>
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

st.title("KM/KMD plot")

left_col, right_col = st.columns([1, 2])

with left_col:
    with open("user_guide.pdf", "rb") as f:
        st.download_button(
            "User guide",
            data=f,
            file_name="user_guide.pdf",
            mime="application/pdf")

    uploaded_file = st.file_uploader("Choose an Excel file", type=["xls", "xlsx"])

if "clear_counter" not in st.session_state:
    st.session_state.clear_counter = 0

if "saved_searches" not in st.session_state:
    st.session_state.saved_searches = []


def add_search():
    q = st.session_state[f"mass_search_{st.session_state.clear_counter}"].strip()
    if q:
        st.session_state.saved_searches.append(q)


with left_col:
    konstant = st.number_input("Enter the conversion factor", value=0.99965856, format="%.8f")

    if uploaded_file is not None:
        show_lines = st.checkbox("B and y lines")
        show_max_dist = st.checkbox("Max. distance")
        show_limit1_area = st.checkbox("Limit 1 area")
        show_limit2_area = st.checkbox("Limit 2 area")
        show_limit1_scatter= st.checkbox("Limit 1 scatter")
        show_limit2_scatter= st.checkbox("Limit 2 scatter")

        search_col, clear_col = st.columns([6, 1])

        with search_col:
            st.text_input(
                "Search by mass",
                key=f"mass_search_{st.session_state.clear_counter}",
                on_change=add_search)

        with clear_col:
            st.markdown("<div style='height: 2.1rem;'></div>", unsafe_allow_html=True)
            clear_matches = st.button("🗑️", key="clear_matches_btn", help="Clear matches", use_container_width=True)
            if clear_matches:
                st.session_state.saved_searches = []
                st.session_state.clear_counter += 1
                st.rerun()

if uploaded_file is not None:
    suffix = Path(uploaded_file.name).suffix.lower()

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    try:
        fig, stats, export_data = plot_graph(tmp_path, konstant, show_lines = show_lines, show_max_dist=show_max_dist,
                         show_limit1_area = show_limit1_area, show_limit1_scatter = show_limit1_scatter, 
                         show_limit2_area = show_limit2_area, show_limit2_scatter= show_limit2_scatter, 
                         search_queries=st.session_state.saved_searches)

        csv_data = build_scatter_csv(
            df_all=export_data["df_all"],
            mask_para=export_data["mask_para"],
            mask_para2=export_data["mask_para2"],
            mask_para_y=export_data["mask_para_y"],
            mask_para2_y=export_data["mask_para2_y"],
            line_b_coords=export_data["line_b_coords"],
            line_y_coords=export_data["line_y_coords"])

        with right_col:
            st.download_button(
                "📥",
                data=csv_data,
                file_name="scatter_export.csv",
                mime="text/csv",
                help = "Export data as CSV")
            st.plotly_chart(fig, use_container_width=True)

        with left_col:
            if show_limit1_scatter:
                total = stats["total"]
                n_b = stats["n_b_limit1"]
                n_y = stats["n_y_limit1"]
                pct_b = (n_b / total) * 100 if total else 0
                pct_y = (n_y / total) * 100 if total else 0
                st.caption(f"Limit 1 — B: {n_b} ({pct_b:.2f}%) | Y: {n_y} ({pct_y:.2f}%)")

            if show_limit2_scatter:
                total = stats["total"]
                n_b = stats["n_b_limit2"]
                n_y = stats["n_y_limit2"]
                pct_b = (n_b / total) * 100 if total else 0
                pct_y = (n_y / total) * 100 if total else 0
                st.caption(f"Limit 2 — B: {n_b} ({pct_b:.2f}%) | Y: {n_y} ({pct_y:.2f}%)")

    except Exception as e:
        st.error(str(e))