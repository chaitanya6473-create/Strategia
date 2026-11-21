"""
Interactive Dark-Themed Plotly Visualizations for Game Theory Simulations.
Includes Iterated PD trajectories, Matching Pennies mixed strategy surfaces,
Monte Carlo convergence charts, and Cake-Cutting division diagrams.
"""

from typing import List, Dict, Any
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def apply_dark_theme(fig: go.Figure, height: int = 380, title: str = "", margin: Dict[str, int] = None) -> go.Figure:
    """Apply consistent dark-mode styling across all Plotly figures."""
    m = margin or dict(l=40, r=40, t=50 if title else 30, b=40)
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(17, 24, 39, 0.6)",
        font=dict(family="Inter, sans-serif", color="#e2e8f0"),
        height=height,
        title=title,
        margin=m,
    )
    fig.update_xaxes(gridcolor="#1f2937", zerolinecolor="#374151")
    fig.update_yaxes(gridcolor="#1f2937", zerolinecolor="#374151")
    return fig


def plot_iterated_pd_history(rounds: List[Dict[str, Any]], strat_a_name: str, strat_b_name: str) -> go.Figure:
    """Plot cumulative payoffs and running averages across rounds in Iterated Prisoner's Dilemma."""
    round_nums = [r["Round"] for r in rounds]
    cum_a = [r["Cumulative A"] for r in rounds]
    cum_b = [r["Cumulative B"] for r in rounds]
    avg_a = [r["Avg A"] for r in rounds]
    avg_b = [r["Avg B"] for r in rounds]

    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Cumulative Total Score", "Running Average Payoff per Round"),
        horizontal_spacing=0.1,
    )

    # Left: Cumulative Score
    fig.add_trace(
        go.Scatter(
            x=round_nums, y=cum_a,
            mode="lines+markers",
            name=f"{strat_a_name} (Cumulative)",
            line=dict(color="#38bdf8", width=2.5),
            marker=dict(size=4),
        ),
        row=1, col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=round_nums, y=cum_b,
            mode="lines+markers",
            name=f"{strat_b_name} (Cumulative)",
            line=dict(color="#a78bfa", width=2.5),
            marker=dict(size=4),
        ),
        row=1, col=1,
    )

    # Right: Running Average Payoff
    fig.add_trace(
        go.Scatter(
            x=round_nums, y=avg_a,
            mode="lines",
            name=f"{strat_a_name} (Avg/Turn)",
            line=dict(color="#38bdf8", width=2, dash="dash"),
        ),
        row=1, col=2,
    )
    fig.add_trace(
        go.Scatter(
            x=round_nums, y=avg_b,
            mode="lines",
            name=f"{strat_b_name} (Avg/Turn)",
            line=dict(color="#a78bfa", width=2, dash="dash"),
        ),
        row=1, col=2,
    )

    # Benchmark lines
    fig.add_hline(y=3.0, line_dash="dot", line_color="#10b981", annotation_text="Mutual Coop (3.0)", row=1, col=2)
    fig.add_hline(y=1.0, line_dash="dot", line_color="#f43f5e", annotation_text="Mutual Defect (1.0)", row=1, col=2)

    apply_dark_theme(fig, height=380)
    fig.update_layout(
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.08, xanchor="center", x=0.5),
    )
    fig.update_xaxes(title_text="Round Number", gridcolor="#1f2937")

    return fig


def plot_matching_pennies_simulation(rounds: List[Dict[str, Any]]) -> go.Figure:
    """Plot cumulative payoffs in Matching Pennies Monte Carlo simulation showing zero-sum balance."""
    round_nums = [r["Round"] for r in rounds]
    cum_a = [r["Cumulative A"] for r in rounds]
    cum_b = [r["Cumulative B"] for r in rounds]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=round_nums, y=cum_a,
            mode="lines",
            name="Player 1 (Matcher)",
            line=dict(color="#38bdf8", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(56, 189, 248, 0.1)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=round_nums, y=cum_b,
            mode="lines",
            name="Player 2 (Mismatcher)",
            line=dict(color="#f43f5e", width=2.5),
            fill="tozeroy",
            fillcolor="rgba(244, 63, 94, 0.1)",
        )
    )

    fig.add_hline(y=0, line_dash="solid", line_color="#64748b", annotation_text="Zero-Sum Balance (0)")

    apply_dark_theme(fig, height=380, title="Monte Carlo Trajectory: Cumulative Payoff Differential")
    fig.update_layout(
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(title_text="Simulation Round")
    fig.update_yaxes(title_text="Cumulative Score")

    return fig


def plot_mixed_strategy_surface() -> go.Figure:
    """
    Generate 3D saddle surface showing Player 1's expected payoff in Matching Pennies:
    E1(p, q) = (2p - 1)(2q - 1)
    """
    p_vals = np.linspace(0.0, 1.0, 35)
    q_vals = np.linspace(0.0, 1.0, 35)
    P, Q = np.meshgrid(p_vals, q_vals)
    E1 = (2 * P - 1) * (2 * Q - 1)

    fig = go.Figure(
        data=[
            go.Surface(
                z=E1, x=P, y=Q,
                colorscale="Viridis",
                colorbar=dict(title="E[Payoff P1]", len=0.7),
                opacity=0.9,
            ),
            go.Scatter3d(
                x=[0.5], y=[0.5], z=[0.0],
                mode="markers+text",
                marker=dict(size=8, color="#f43f5e"),
                text=["Nash Equilibrium (0.5, 0.5)"],
                textposition="top center",
                name="Saddle Equilibrium",
            ),
        ]
    )

    fig.update_layout(
        title="Matching Pennies: 3D Expected Payoff Surface (Minimax Saddle Point)",
        scene=dict(
            xaxis=dict(title="Pr(P1 Heads)", backgroundcolor="#0f172a", gridcolor="#334155"),
            yaxis=dict(title="Pr(P2 Heads)", backgroundcolor="#0f172a", gridcolor="#334155"),
            zaxis=dict(title="P1 Expected Payoff", backgroundcolor="#0f172a", gridcolor="#334155"),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#e2e8f0"),
        height=480,
        margin=dict(l=20, r=20, t=50, b=20),
    )

    return fig


def plot_mixed_strategy_2d_curves(fixed_q: float) -> go.Figure:
    """
    Plot 2D line of Player 1's expected payoff as a function of p,
    given a specific probability q chosen by Player 2.
    """
    p_vals = np.linspace(0.0, 1.0, 100)
    e1_vals = (2 * p_vals - 1) * (2 * fixed_q - 1)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=p_vals, y=e1_vals,
            mode="lines",
            name=f"E[u₁] when P2 plays q={fixed_q:.2f}",
            line=dict(color="#06b6d4", width=3),
        )
    )

    # Reference line at 0
    fig.add_hline(y=0, line_dash="dash", line_color="#64748b")
    fig.add_vline(x=0.5, line_dash="dot", line_color="#10b981", annotation_text="p=0.5 (Unexploitable)")

    apply_dark_theme(fig, height=320, title=f"Player 1 Expected Payoff vs P(Heads), Given Player 2 P(Heads) = {fixed_q:.2f}")
    fig.update_xaxes(title_text="Player 1 Probability of Heads (p)")
    fig.update_yaxes(title_text="Expected Payoff to Player 1", range=[-1.1, 1.1])

    return fig


def plot_cake_division(
    cut_position: float,
    chooser_piece: str,
    cutter_share: float,
    chooser_share: float,
) -> go.Figure:
    """Render an interactive visual diagram of the cake division and allocation."""
    left_piece = cut_position
    right_piece = 100.0 - cut_position

    left_owner = "Chooser" if chooser_piece == "Left Piece" else "Cutter"
    right_owner = "Cutter" if chooser_piece == "Left Piece" else "Chooser"

    left_color = "#38bdf8" if left_owner == "Chooser" else "#a78bfa"
    right_color = "#38bdf8" if right_owner == "Chooser" else "#a78bfa"

    fig = go.Figure()

    # Left Piece Bar
    fig.add_trace(
        go.Bar(
            y=["Cake Allocation"],
            x=[left_piece],
            name=f"Left ({left_piece:.1f}%) → {left_owner}",
            orientation="h",
            marker=dict(color=left_color),
            text=f"Left: {left_piece:.1f}% ({left_owner})",
            textposition="inside",
        )
    )

    # Right Piece Bar
    fig.add_trace(
        go.Bar(
            y=["Cake Allocation"],
            x=[right_piece],
            name=f"Right ({right_piece:.1f}%) → {right_owner}",
            orientation="h",
            marker=dict(color=right_color),
            text=f"Right: {right_piece:.1f}% ({right_owner})",
            textposition="inside",
        )
    )

    # Cut line annotation
    fig.add_vline(
        x=cut_position,
        line_width=3,
        line_dash="solid",
        line_color="#f59e0b",
        annotation_text=f"✂️ Cut at {cut_position:.1f}%",
        annotation_position="top",
    )

    apply_dark_theme(fig, height=200, margin=dict(l=20, r=20, t=50, b=30))
    fig.update_layout(
        barmode="stack",
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.1, xanchor="center", x=0.5),
    )
    fig.update_xaxes(range=[0, 100], title_text="Cake Span (0% to 100%)", gridcolor="#1f2937")
    fig.update_yaxes(showticklabels=False)

    return fig


def plot_heterogeneous_cake_densities(
    cut_position: float,
    cutter_half1_w: float,
    chooser_half1_w: float,
) -> go.Figure:
    """Plot subjective valuation density curves for both Cutter and Chooser across the cake."""
    x = np.array([0, 50, 50.001, 100])
    # Cutter density
    y_cutter = np.array([
        (cutter_half1_w / 50.0), (cutter_half1_w / 50.0),
        ((100.0 - cutter_half1_w) / 50.0), ((100.0 - cutter_half1_w) / 50.0)
    ])
    # Chooser density
    y_chooser = np.array([
        (chooser_half1_w / 50.0), (chooser_half1_w / 50.0),
        ((100.0 - chooser_half1_w) / 50.0), ((100.0 - chooser_half1_w) / 50.0)
    ])

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x, y=y_cutter,
            mode="lines",
            name="Cutter Valuation Density",
            line=dict(color="#a78bfa", width=3),
            fill="tozeroy",
            fillcolor="rgba(167, 139, 250, 0.15)",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=x, y=y_chooser,
            mode="lines",
            name="Chooser Valuation Density",
            line=dict(color="#38bdf8", width=3),
            fill="tozeroy",
            fillcolor="rgba(56, 189, 248, 0.15)",
        )
    )

    fig.add_vline(
        x=cut_position,
        line_width=3,
        line_color="#f59e0b",
        annotation_text=f"✂️ Cut: {cut_position:.1f}%",
    )
    fig.add_vline(x=50, line_dash="dot", line_color="#64748b", annotation_text="Flavor Boundary (50%)")

    apply_dark_theme(fig, height=320, title="Subjective Value Densities: Flavor 1 (Left 0-50%) vs Flavor 2 (Right 50-100%)")
    fig.update_layout(
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
    )
    fig.update_xaxes(title_text="Cake Position (%)")
    fig.update_yaxes(title_text="Relative Value Density")

    return fig
