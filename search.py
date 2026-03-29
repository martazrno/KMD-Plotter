import numpy as np
import plotly.graph_objects as go

def add_search_matches(fig, df_all, x, y, search_queries):
    search_queries = search_queries or []
    all_match_idx = np.array([], dtype=int)

    for q in search_queries:
        q = str(q).strip()
        if not q:
            continue
        try:
            float(q)
            mass_str = df_all["Mass"].map(lambda v: f"{float(v):.4f}")
            match_idx = np.flatnonzero(mass_str.str.startswith(q).to_numpy())
            all_match_idx = np.union1d(all_match_idx, match_idx)
        except ValueError:
            continue

    if all_match_idx.size > 0:
        fig.add_trace(go.Scattergl(
            x=x[all_match_idx],
            y=y[all_match_idx],
            mode="markers",
            marker=dict(size=6, color="red"),
            name="Matches",
        ))
        fig.add_trace(go.Scatter(
            x=x[all_match_idx],
            y=y[all_match_idx],
            mode="text",
            text=[f"{km:.3f}, {kmd:.4f}" for km, kmd in zip(x[all_match_idx], y[all_match_idx])],
            textposition="top right",
            showlegend=False,
        ))