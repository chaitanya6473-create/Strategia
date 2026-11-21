"""
Interactive Payoff Matrix Visualizer for 2x2 Strategic Form Games.
Renders responsive HTML grids with best-response badges and Nash equilibrium highlights.
"""

from typing import List, Tuple, Dict, Any, Optional
import streamlit as st
from ui.theme import render_html


def render_payoff_matrix(
    row_actions: List[str],
    col_actions: List[str],
    payoffs: List[List[Tuple[float, float]]],
    row_name: str = "Player 1",
    col_name: str = "Player 2",
    a_best: Optional[Dict[int, List[int]]] = None,
    b_best: Optional[Dict[int, List[int]]] = None,
    selected_cell: Optional[Tuple[int, int]] = None,
    highlight_nash: bool = True,
):
    """
    Render a 2x2 payoff matrix with best response markers and Nash equilibrium highlights.
    Constructed without leading indentation to ensure CommonMark doesn't treat it as a code block.
    """
    # Detect Nash equilibria if best responses are provided
    is_nash = [[False, False], [False, False]]
    if a_best and b_best:
        for i in range(2):
            for j in range(2):
                if i in a_best.get(j, []) and j in b_best.get(i, []):
                    is_nash[i][j] = True

    # Build clean HTML without blank lines or leading whitespace indentation
    parts = []
    parts.append('<div style="background: #111827; border: 1px solid #1f2937; border-radius: 12px; padding: 1.25rem; margin: 1rem 0;">')
    parts.append('<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">')
    parts.append(f'<div style="font-size: 0.85rem; color: #94a3b8;"><span style="color: #38bdf8; font-weight: 700;">■ {row_name}</span> (Row) vs <span style="color: #a78bfa; font-weight: 700;">■ {col_name}</span> (Column)</div>')
    parts.append('<div style="font-size: 0.75rem; color: #64748b;">Format: (<span style="color: #38bdf8;">u₁</span>, <span style="color: #a78bfa;">u₂</span>)</div>')
    parts.append('</div>')

    # Table
    parts.append('<table style="width: 100%; border-collapse: separate; border-spacing: 8px; font-family: monospace;">')
    parts.append('<thead><tr>')
    parts.append('<th style="width: 25%; background: transparent; border: none;"></th>')
    parts.append(f'<th style="width: 37.5%; background: #1e293b; color: #94a3b8; font-weight: 600; padding: 10px 14px; border-radius: 6px; text-align: center; font-size: 0.85rem; border: 1px solid #334155;">{col_name}:<br><span style="color: #ffffff; font-weight: 700;">{col_actions[0]}</span></th>')
    parts.append(f'<th style="width: 37.5%; background: #1e293b; color: #94a3b8; font-weight: 600; padding: 10px 14px; border-radius: 6px; text-align: center; font-size: 0.85rem; border: 1px solid #334155;">{col_name}:<br><span style="color: #ffffff; font-weight: 700;">{col_actions[1]}</span></th>')
    parts.append('</tr></thead>')
    parts.append('<tbody>')

    for i in range(2):
        parts.append('<tr>')
        parts.append(f'<td style="background: #1e293b; color: #94a3b8; font-weight: 600; padding: 10px 14px; border-radius: 6px; text-align: right; font-size: 0.85rem; border: 1px solid #334155;">{row_name}:<br><span style="color: #38bdf8; font-weight: 700;">{row_actions[i]}</span></td>')

        for j in range(2):
            p1_val, p2_val = payoffs[i][j]
            is_cell_selected = (selected_cell == (i, j))
            cell_is_nash = is_nash[i][j] and highlight_nash

            # Cell styles
            cell_style = "background: #111827; border: 1px solid #1f2937; border-radius: 8px; padding: 14px 12px; text-align: center;"
            if cell_is_nash:
                cell_style = "background: rgba(16, 185, 129, 0.15); border: 2px solid #10b981; border-radius: 8px; padding: 14px 12px; text-align: center; box-shadow: 0 0 15px rgba(16, 185, 129, 0.3);"
            elif is_cell_selected:
                cell_style = "background: rgba(6, 182, 212, 0.15); border: 2px solid #06b6d4; border-radius: 8px; padding: 14px 12px; text-align: center; box-shadow: 0 0 15px rgba(6, 182, 212, 0.3);"

            # Best responses
            p1_is_br = (a_best is not None) and (i in a_best.get(j, []))
            p2_is_br = (b_best is not None) and (j in b_best.get(i, []))

            br1_badge = '<span style="display: inline-block; background: rgba(16, 185, 129, 0.25); color: #34d399; font-size: 0.65rem; padding: 1px 4px; border-radius: 3px; margin-left: 2px; vertical-align: super; font-weight: 600;" title="Best Response for Player 1">BR₁</span>' if p1_is_br else ''
            br2_badge = '<span style="display: inline-block; background: rgba(167, 139, 250, 0.25); color: #c4b5fd; font-size: 0.65rem; padding: 1px 4px; border-radius: 3px; margin-left: 2px; vertical-align: super; font-weight: 600;" title="Best Response for Player 2">BR₂</span>' if p2_is_br else ''
            nash_badge = '<div style="margin-top: 5px;"><span style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4); border-radius: 6px; padding: 2px 8px; font-size: 0.72rem; font-weight: 700;">⭐ Nash Equilibrium</span></div>' if cell_is_nash else ''
            selected_badge = '<div style="margin-top: 5px;"><span style="background: rgba(6, 182, 212, 0.2); color: #38bdf8; border: 1px solid rgba(6, 182, 212, 0.4); border-radius: 6px; padding: 2px 8px; font-size: 0.72rem; font-weight: 700;">👉 Selected State</span></div>' if (is_cell_selected and not cell_is_nash) else ''

            parts.append(f'<td style="{cell_style}">')
            parts.append(f'<div style="font-size: 1.25rem; font-weight: 700; font-family: monospace; display: flex; justify-content: center; align-items: center; gap: 6px;">')
            parts.append(f'<span>(<span style="color: #38bdf8; font-weight: 800;">{p1_val:g}</span>{br1_badge},</span>')
            parts.append(f'<span><span style="color: #a78bfa; font-weight: 800;">{p2_val:g}</span>{br2_badge})</span>')
            parts.append('</div>')
            parts.append(nash_badge)
            parts.append(selected_badge)
            parts.append('</td>')

        parts.append('</tr>')

    parts.append('</tbody></table>')
    parts.append('</div>')

    html_str = "".join(parts)
    render_html(html_str)
