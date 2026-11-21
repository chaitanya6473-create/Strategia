"""
Game Solver Engine for 2x2 Strategic Form Games.
Computes best responses, dominant strategies (strict and weak),
pure-strategy Nash equilibria, and mixed-strategy Nash equilibria.
"""

from typing import List, Tuple, Dict, Any, Optional

PRESET_GAMES: Dict[str, Dict[str, Any]] = {
    "Prisoner's Dilemma": {
        "description": "Two suspects face charges. Individually rational choices (defecting) lead to a Pareto-inferior outcome compared to mutual cooperation.",
        "row_name": "Suspect 1",
        "col_name": "Suspect 2",
        "row_actions": ["Remain Silent (Cooperate)", "Confess (Defect)"],
        "col_actions": ["Remain Silent (Cooperate)", "Confess (Defect)"],
        "payoffs": [
            [(3.0, 3.0), (0.0, 5.0)],
            [(5.0, 0.0), (1.0, 1.0)],
        ],
        "category": "Social Dilemma",
    },
    "Matching Pennies": {
        "description": "A classic zero-sum game of pure conflict. Player 1 wants choices to match; Player 2 wants choices to mismatch. No pure Nash equilibrium exists.",
        "row_name": "Matcher (Player 1)",
        "col_name": "Mismatcher (Player 2)",
        "row_actions": ["Heads", "Tails"],
        "col_actions": ["Heads", "Tails"],
        "payoffs": [
            [(1.0, -1.0), (-1.0, 1.0)],
            [(-1.0, 1.0), (1.0, -1.0)],
        ],
        "category": "Zero-Sum",
    },
    "Stag Hunt (Coordination)": {
        "description": "Two hunters can cooperate to hunt a Stag (high payoff) or defect alone to hunt a Hare (safe, lower payoff). Tests trust and risk dominance.",
        "row_name": "Hunter 1",
        "col_name": "Hunter 2",
        "row_actions": ["Hunt Stag", "Hunt Hare"],
        "col_actions": ["Hunt Stag", "Hunt Hare"],
        "payoffs": [
            [(4.0, 4.0), (0.0, 3.0)],
            [(3.0, 0.0), (2.0, 2.0)],
        ],
        "category": "Coordination",
    },
    "Battle of the Sexes": {
        "description": "Two partners want to spend the evening together but prefer different events (Opera vs Football). Two pure equilibria with conflicting preferences.",
        "row_name": "Partner A",
        "col_name": "Partner B",
        "row_actions": ["Opera", "Football"],
        "col_actions": ["Opera", "Football"],
        "payoffs": [
            [(3.0, 2.0), (0.0, 0.0)],
            [(0.0, 0.0), (2.0, 3.0)],
        ],
        "category": "Coordination with Conflict",
    },
    "Hawk-Dove / Chicken": {
        "description": "Two drivers speeding towards each other or two animals competing for a resource. Swerving (Dove) avoids mutual catastrophe (Hawk vs Hawk).",
        "row_name": "Player 1",
        "col_name": "Player 2",
        "row_actions": ["Swerve (Dove)", "Stay Course (Hawk)"],
        "col_actions": ["Swerve (Dove)", "Stay Course (Hawk)"],
        "payoffs": [
            [(0.0, 0.0), (-1.0, 2.0)],
            [(2.0, -1.0), (-5.0, -5.0)],
        ],
        "category": "Anti-Coordination",
    },
    "Pure Coordination Game": {
        "description": "Two drivers approaching on a narrow road must choose which side to drive on. Both benefit equally from coordinating on either convention.",
        "row_name": "Driver 1",
        "col_name": "Driver 2",
        "row_actions": ["Drive Left", "Drive Right"],
        "col_actions": ["Drive Left", "Drive Right"],
        "payoffs": [
            [(10.0, 10.0), (0.0, 0.0)],
            [(0.0, 0.0), (10.0, 10.0)],
        ],
        "category": "Pure Coordination",
    },
    "Deadlock": {
        "description": "Unlike Prisoner's Dilemma, mutual defection is both the dominant strategy equilibrium AND Pareto optimal. There is no dilemma.",
        "row_name": "Player 1",
        "col_name": "Player 2",
        "row_actions": ["Action A", "Action B"],
        "col_actions": ["Action A", "Action B"],
        "payoffs": [
            [(1.0, 1.0), (0.0, 3.0)],
            [(3.0, 0.0), (2.0, 2.0)],
        ],
        "category": "Dominant Strategy",
    },
}


def analyze_2x2_game(
    payoffs: List[List[Tuple[float, float]]],
    row_actions: List[str],
    col_actions: List[str],
    row_name: str = "Player 1",
    col_name: str = "Player 2",
) -> Dict[str, Any]:
    """
    Comprehensively analyze any 2x2 strategic-form game.
    Returns best responses, dominant strategies, pure Nash equilibria,
    mixed-strategy Nash equilibrium, and step-by-step educational explanations.
    """
    A = [[payoffs[i][j][0] for j in range(2)] for i in range(2)]
    B = [[payoffs[i][j][1] for j in range(2)] for i in range(2)]

    # 1. Best Responses
    # For Player 1 (Row): given Player 2 chooses col j
    a_best: Dict[int, List[int]] = {}
    for j in range(2):
        col_payoffs = [A[0][j], A[1][j]]
        max_p = max(col_payoffs)
        a_best[j] = [i for i in range(2) if col_payoffs[i] == max_p]

    # For Player 2 (Col): given Player 1 chooses row i
    b_best: Dict[int, List[int]] = {}
    for i in range(2):
        row_payoffs = [B[i][0], B[i][1]]
        max_p = max(row_payoffs)
        b_best[i] = [j for j in range(2) if row_payoffs[j] == max_p]

    # 2. Pure-Strategy Nash Equilibria
    pure_nash = []
    for i in range(2):
        for j in range(2):
            if i in a_best[j] and j in b_best[i]:
                pure_nash.append({
                    "row_idx": i,
                    "col_idx": j,
                    "row_action": row_actions[i],
                    "col_action": col_actions[j],
                    "payoffs": (A[i][j], B[i][j]),
                })

    # 3. Dominant Strategies for Player 1
    p1_strict_dom = None
    p1_weak_dom = None

    if A[0][0] > A[1][0] and A[0][1] > A[1][1]:
        p1_strict_dom = 0
    elif A[1][0] > A[0][0] and A[1][1] > A[0][1]:
        p1_strict_dom = 1

    if p1_strict_dom is None:
        if (A[0][0] >= A[1][0] and A[0][1] >= A[1][1]) and (A[0][0] > A[1][0] or A[0][1] > A[1][1]):
            p1_weak_dom = 0
        elif (A[1][0] >= A[0][0] and A[1][1] >= A[0][1]) and (A[1][0] > A[0][0] or A[1][1] > A[0][1]):
            p1_weak_dom = 1

    # Dominant Strategies for Player 2
    p2_strict_dom = None
    p2_weak_dom = None

    if B[0][0] > B[0][1] and B[1][0] > B[1][1]:
        p2_strict_dom = 0
    elif B[0][1] > B[0][0] and B[1][1] > B[1][0]:
        p2_strict_dom = 1

    if p2_strict_dom is None:
        if (B[0][0] >= B[0][1] and B[1][0] >= B[1][1]) and (B[0][0] > B[0][1] or B[1][0] > B[1][1]):
            p2_weak_dom = 0
        elif (B[0][1] >= B[0][0] and B[1][1] >= B[1][0]) and (B[0][1] > B[0][0] or B[1][1] > B[1][0]):
            p2_weak_dom = 1

    # 4. Mixed-Strategy Nash Equilibrium
    # Let p = Pr(Player 1 plays Row 0), q = Pr(Player 2 plays Col 0)
    # P1 indifference condition: q*A00 + (1-q)*A01 = q*A10 + (1-q)*A11
    # q * (A00 - A01 - A10 + A11) = A11 - A01
    denom_a = (A[0][0] - A[0][1] - A[1][0] + A[1][1])
    num_a = A[1][1] - A[0][1]

    denom_b = (B[0][0] - B[0][1] - B[1][0] + B[1][1])
    num_b = B[1][1] - B[1][0]

    mixed_nash = None
    if abs(denom_a) > 1e-9 and abs(denom_b) > 1e-9:
        q_star = num_a / denom_a
        p_star = num_b / denom_b

        # Check if probabilities are strictly between 0 and 1 (strictly mixed)
        if 0.0 < p_star < 1.0 and 0.0 < q_star < 1.0:
            exp_payoff_a = q_star * A[0][0] + (1 - q_star) * A[0][1]
            exp_payoff_b = p_star * B[0][0] + (1 - p_star) * B[1][0]
            mixed_nash = {
                "p_star": p_star,  # Pr(Row 0)
                "q_star": q_star,  # Pr(Col 0)
                "p_row0": p_star,
                "p_row1": 1.0 - p_star,
                "q_col0": q_star,
                "q_col1": 1.0 - q_star,
                "expected_a": exp_payoff_a,
                "expected_b": exp_payoff_b,
                "p_formula": f"({B[1][1]:g} - {B[1][0]:g}) / ({denom_b:g}) = {p_star:.3f}",
                "q_formula": f"({A[1][1]:g} - {A[0][1]:g}) / ({denom_a:g}) = {q_star:.3f}",
            }

    # 5. Is the game Zero-Sum?
    is_zero_sum = all(abs(A[i][j] + B[i][j]) < 1e-9 for i in range(2) for j in range(2))

    # 6. Pareto Optimal Outcomes
    all_outcomes = [(i, j, A[i][j], B[i][j]) for i in range(2) for j in range(2)]
    pareto_optimal = []
    for i, j, ua, ub in all_outcomes:
        dominated = False
        for oi, oj, oua, oub in all_outcomes:
            if (oua >= ua and oub >= ub) and (oua > ua or oub > ub):
                dominated = True
                break
        if not dominated:
            pareto_optimal.append((i, j, row_actions[i], col_actions[j], (ua, ub)))

    # 7. Generate Step-by-Step Explanations
    explanations = []

    # Best response explanation
    for j in range(2):
        col_act = col_actions[j]
        best_rows = [row_actions[r] for r in a_best[j]]
        payoffs_str = f"{row_actions[0]}: {A[0][j]:g}, {row_actions[1]}: {A[1][j]:g}"
        explanations.append(
            f"**{row_name} given {col_name} plays '{col_act}'**: payoffs are [{payoffs_str}]. "
            f"Best response is **{', '.join(best_rows)}** (payoff = {max(A[0][j], A[1][j]):g})."
        )

    for i in range(2):
        row_act = row_actions[i]
        best_cols = [col_actions[c] for c in b_best[i]]
        payoffs_str = f"{col_actions[0]}: {B[i][0]:g}, {col_actions[1]}: {B[i][1]:g}"
        explanations.append(
            f"**{col_name} given {row_name} plays '{row_act}'**: payoffs are [{payoffs_str}]. "
            f"Best response is **{', '.join(best_cols)}** (payoff = {max(B[i][0], B[i][1]):g})."
        )

    return {
        "payoffs": payoffs,
        "row_actions": row_actions,
        "col_actions": col_actions,
        "row_name": row_name,
        "col_name": col_name,
        "a_best": a_best,
        "b_best": b_best,
        "pure_nash": pure_nash,
        "p1_strict_dom": p1_strict_dom,
        "p1_weak_dom": p1_weak_dom,
        "p2_strict_dom": p2_strict_dom,
        "p2_weak_dom": p2_weak_dom,
        "mixed_nash": mixed_nash,
        "is_zero_sum": is_zero_sum,
        "pareto_optimal": pareto_optimal,
        "explanations": explanations,
    }
