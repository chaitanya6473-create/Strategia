"""
Cake-Cutting & Fair Division Mechanism Engine.
Implements Cut-and-Choose for both homogeneous and heterogeneous resource allocations.
Evaluates fairness criteria: Proportionality, Envy-Freeness, Equitability, and Pareto Efficiency.
"""

from typing import Dict, Any, Tuple


def evaluate_homogeneous_cut(cut_position: float, chooser_pick_mode: str = "Rational (Picks Max)") -> Dict[str, Any]:
    """
    Evaluate cut-and-choose on a homogeneous cake of size 100%.
    cut_position: percentage in [0, 100] where Cutter cuts the cake.
    chooser_pick_mode: 'Rational (Picks Max)', 'Forced Left', 'Forced Right'
    """
    left_piece = cut_position
    right_piece = 100.0 - cut_position

    if chooser_pick_mode == "Rational (Picks Max)":
        if left_piece >= right_piece:
            chooser_piece_name = "Left Piece"
            chooser_share = left_piece
            cutter_share = right_piece
            cutter_piece_name = "Right Piece"
        else:
            chooser_piece_name = "Right Piece"
            chooser_share = right_piece
            cutter_share = left_piece
            cutter_piece_name = "Left Piece"
    elif chooser_pick_mode == "Forced Left":
        chooser_piece_name = "Left Piece"
        chooser_share = left_piece
        cutter_share = right_piece
        cutter_piece_name = "Right Piece"
    else:  # Forced Right
        chooser_piece_name = "Right Piece"
        chooser_share = right_piece
        cutter_share = left_piece
        cutter_piece_name = "Left Piece"

    # Fairness checks
    is_proportional = (cutter_share >= 50.0 - 1e-5) and (chooser_share >= 50.0 - 1e-5)
    cutter_envies = cutter_share < chooser_share - 1e-5
    chooser_envies = False if chooser_pick_mode == "Rational (Picks Max)" else (chooser_share < cutter_share - 1e-5)
    is_envy_free = not cutter_envies and not chooser_envies
    is_equitable = abs(cutter_share - chooser_share) < 1e-5

    # Strategic explanation
    if abs(cut_position - 50.0) < 1e-5:
        strategic_summary = (
            "**Optimal Cut (50/50)**: The cutter cut the cake into two equal halves. "
            "Regardless of which slice the chooser takes, both players receive exactly 50%. "
            "The outcome is both **Proportional** and **Envy-Free**."
        )
    elif cut_position > 50.0:
        if chooser_pick_mode == "Rational (Picks Max)":
            strategic_summary = (
                f"**Greed Penalty**: The cutter attempted to create an asymmetric division ({cut_position:.1f}% vs {right_piece:.1f}%). "
                f"Because the chooser moves second, they rationally seized the larger piece ({left_piece:.1f}%), "
                f"leaving the cutter with only {right_piece:.1f}%. Cutter is penalized for asymmetry!"
            )
        else:
            strategic_summary = f"Cutter created pieces of {left_piece:.1f}% and {right_piece:.1f}%. Chooser selected {chooser_piece_name}."
    else:  # cut_position < 50
        if chooser_pick_mode == "Rational (Picks Max)":
            strategic_summary = (
                f"**Greed Penalty**: The cutter cut at {cut_position:.1f}%, making the right piece larger ({right_piece:.1f}%). "
                f"The chooser claimed the larger right piece, leaving the cutter with {left_piece:.1f}%."
            )
        else:
            strategic_summary = f"Cutter created pieces of {left_piece:.1f}% and {right_piece:.1f}%. Chooser selected {chooser_piece_name}."

    return {
        "cut_position": cut_position,
        "left_piece": left_piece,
        "right_piece": right_piece,
        "chooser_piece": chooser_piece_name,
        "cutter_piece": cutter_piece_name,
        "cutter_share": cutter_share,
        "chooser_share": chooser_share,
        "is_proportional": is_proportional,
        "is_envy_free": is_envy_free,
        "is_equitable": is_equitable,
        "cutter_envies": cutter_envies,
        "chooser_envies": chooser_envies,
        "strategic_summary": strategic_summary,
    }


def evaluate_heterogeneous_cut(
    cut_position: float,
    cutter_half1_weight: float = 70.0,
    chooser_half1_weight: float = 30.0,
) -> Dict[str, Any]:
    """
    Heterogeneous cake division:
    The cake has two halves: Section A [0, 50] (e.g. Chocolate) and Section B [50, 100] (e.g. Strawberry).
    cutter_half1_weight: % of total value Cutter places on Section A (Section B is 100 - weight).
    chooser_half1_weight: % of total value Chooser places on Section A.
    cut_position: cut line in [0, 100].
    """
    w1_a = cutter_half1_weight / 100.0
    w1_b = (100.0 - cutter_half1_weight) / 100.0

    w2_a = chooser_half1_weight / 100.0
    w2_b = (100.0 - chooser_half1_weight) / 100.0

    def calc_val(cut: float, w_a: float, w_b: float) -> Tuple[float, float]:
        """Returns (value_left, value_right) out of 100%."""
        if cut <= 50.0:
            val_left = (cut / 50.0) * w_a
            val_right = ((50.0 - cut) / 50.0) * w_a + w_b
        else:
            val_left = w_a + ((cut - 50.0) / 50.0) * w_b
            val_right = ((100.0 - cut) / 50.0) * w_b
        return val_left * 100.0, val_right * 100.0

    cutter_v_left, cutter_v_right = calc_val(cut_position, w1_a, w1_b)
    chooser_v_left, chooser_v_right = calc_val(cut_position, w2_a, w2_b)

    # Chooser picks whichever piece provides higher subjective valuation
    if chooser_v_left >= chooser_v_right:
        chooser_picked = "Left Piece"
        chooser_perceived_val = chooser_v_left
        cutter_perceived_val = cutter_v_right
        chooser_eval_of_cutter = chooser_v_right
        cutter_eval_of_chooser = cutter_v_left
    else:
        chooser_picked = "Right Piece"
        chooser_perceived_val = chooser_v_right
        cutter_perceived_val = cutter_v_left
        chooser_eval_of_cutter = chooser_v_left
        cutter_eval_of_chooser = cutter_v_right

    # Fairness Audits
    cutter_prop = cutter_perceived_val >= 50.0 - 1e-4
    chooser_prop = chooser_perceived_val >= 50.0 - 1e-4
    is_proportional = cutter_prop and chooser_prop

    cutter_envies = cutter_perceived_val < cutter_eval_of_chooser - 1e-4
    chooser_envies = chooser_perceived_val < chooser_eval_of_cutter - 1e-4
    is_envy_free = not cutter_envies and not chooser_envies

    total_social_satisfaction = cutter_perceived_val + chooser_perceived_val

    return {
        "cut_position": cut_position,
        "cutter_half1_weight": cutter_half1_weight,
        "chooser_half1_weight": chooser_half1_weight,
        "cutter_v_left": cutter_v_left,
        "cutter_v_right": cutter_v_right,
        "chooser_v_left": chooser_v_left,
        "chooser_v_right": chooser_v_right,
        "chooser_picked": chooser_picked,
        "cutter_perceived_val": cutter_perceived_val,
        "chooser_perceived_val": chooser_perceived_val,
        "is_proportional": is_proportional,
        "is_envy_free": is_envy_free,
        "cutter_envies": cutter_envies,
        "chooser_envies": chooser_envies,
        "total_social_satisfaction": total_social_satisfaction,
    }
