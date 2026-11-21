"""
Iterated Prisoner's Dilemma Simulator & Tournament Engine.
Implements classic Axelrod strategies and multi-round simulations.
"""

from typing import List, Tuple, Dict, Any, Callable
import random

ACTIONS = ["Cooperate", "Defect"]
# Standard Axelrod utilities: T=5, R=3, P=1, S=0
PD_PAYOFFS: Dict[Tuple[str, str], Tuple[float, float]] = {
    ("Cooperate", "Cooperate"): (3.0, 3.0),
    ("Cooperate", "Defect"): (0.0, 5.0),
    ("Defect", "Cooperate"): (5.0, 0.0),
    ("Defect", "Defect"): (1.0, 1.0),
}


class Strategy:
    def __init__(self, name: str, description: str, func: Callable):
        self.name = name
        self.description = description
        self.func = func

    def get_action(self, my_history: List[str], opp_history: List[str]) -> str:
        return self.func(my_history, opp_history)


def tit_for_tat(my_history: List[str], opp_history: List[str]) -> str:
    """Starts with Cooperate, then mirrors the opponent's previous move."""
    if not opp_history:
        return "Cooperate"
    return opp_history[-1]


def always_cooperate(my_history: List[str], opp_history: List[str]) -> str:
    """Always Cooperates unconditionally (The Saint)."""
    return "Cooperate"


def always_defect(my_history: List[str], opp_history: List[str]) -> str:
    """Always Defects unconditionally (The Cheater)."""
    return "Defect"


def grim_trigger(my_history: List[str], opp_history: List[str]) -> str:
    """Cooperates until the opponent defects once, then defects forever."""
    if "Defect" in opp_history:
        return "Defect"
    return "Cooperate"


def random_agent(my_history: List[str], opp_history: List[str]) -> str:
    """Randomly flips between Cooperate and Defect with equal probability."""
    return random.choice(["Cooperate", "Defect"])


def pavlov(my_history: List[str], opp_history: List[str]) -> str:
    """Win-Stay, Lose-Shift: repeats move if payoff was high (3 or 5), shifts if 0 or 1."""
    if not my_history:
        return "Cooperate"
    last_my = my_history[-1]
    last_opp = opp_history[-1]
    last_payoff = PD_PAYOFFS[(last_my, last_opp)][0]
    if last_payoff in [3.0, 5.0]:  # Win / Good outcome -> Stay
        return last_my
    else:  # Lose / Poor outcome -> Shift
        return "Defect" if last_my == "Cooperate" else "Cooperate"


def tit_for_two_tats(my_history: List[str], opp_history: List[str]) -> str:
    """Forgiving: defects only if opponent defected on BOTH of the previous two turns."""
    if len(opp_history) < 2:
        return "Cooperate"
    if opp_history[-1] == "Defect" and opp_history[-2] == "Defect":
        return "Defect"
    return "Cooperate"


def suspicious_tit_for_tat(my_history: List[str], opp_history: List[str]) -> str:
    """Starts with Defect, then plays Tit-for-Tat."""
    if not opp_history:
        return "Defect"
    return opp_history[-1]


STRATEGY_REGISTRY: Dict[str, Strategy] = {
    "Tit-for-Tat": Strategy(
        "Tit-for-Tat",
        "Starts by cooperating, then copies whatever the opponent did in the previous round. Nice, retaliatory, and forgiving.",
        tit_for_tat,
    ),
    "Always Cooperate": Strategy(
        "Always Cooperate",
        "Unconditionally cooperates on every single turn. Highly vulnerable to exploitation by defectors.",
        always_cooperate,
    ),
    "Always Defect": Strategy(
        "Always Defect",
        "Unconditionally defects on every single turn. The dominant strategy in a single-shot game.",
        always_defect,
    ),
    "Grim Trigger (Grudger)": Strategy(
        "Grim Trigger (Grudger)",
        "Cooperates until the opponent defects even once; from that moment on, defects forever without forgiveness.",
        grim_trigger,
    ),
    "Pavlov (Win-Stay, Lose-Shift)": Strategy(
        "Pavlov (Win-Stay, Lose-Shift)",
        "Cooperates if both cooperated or both defected; defects if exploited or exploring. Rewards success and corrects errors.",
        pavlov,
    ),
    "Tit-for-Two-Tats": Strategy(
        "Tit-for-Two-Tats",
        "Extra forgiving: defects only if the opponent defects twice in succession. Designed to prevent vendettas.",
        tit_for_two_tats,
    ),
    "Suspicious Tit-for-Tat": Strategy(
        "Suspicious Tit-for-Tat",
        "Starts by defecting on Round 1, then mirrors opponent's move thereafter.",
        suspicious_tit_for_tat,
    ),
    "Random Agent": Strategy(
        "Random Agent",
        "Chooses randomly with a 50/50 probability regardless of past history.",
        random_agent,
    ),
}


def simulate_ipd_match(
    strategy_a_name: str,
    strategy_b_name: str,
    num_rounds: int = 50,
    noise_rate: float = 0.0,
) -> Dict[str, Any]:
    """
    Simulate an Iterated Prisoner's Dilemma match between two strategies.
    Optional noise_rate introduces accidental misimplementations (trembling hand).
    """
    strat_a = STRATEGY_REGISTRY[strategy_a_name]
    strat_b = STRATEGY_REGISTRY[strategy_b_name]

    history_a: List[str] = []
    history_b: List[str] = []
    rounds_data = []

    cum_a = 0.0
    cum_b = 0.0

    for r in range(1, num_rounds + 1):
        act_a = strat_a.get_action(history_a, history_b)
        act_b = strat_b.get_action(history_b, history_a)

        # Apply noise if specified
        if noise_rate > 0.0:
            if random.random() < noise_rate:
                act_a = "Defect" if act_a == "Cooperate" else "Cooperate"
            if random.random() < noise_rate:
                act_b = "Defect" if act_b == "Cooperate" else "Cooperate"

        history_a.append(act_a)
        history_b.append(act_b)

        payoff_a, payoff_b = PD_PAYOFFS[(act_a, act_b)]
        cum_a += payoff_a
        cum_b += payoff_b

        rounds_data.append({
            "Round": r,
            "Action A": act_a,
            "Action B": act_b,
            "Payoff A": payoff_a,
            "Payoff B": payoff_b,
            "Cumulative A": cum_a,
            "Cumulative B": cum_b,
            "Avg A": cum_a / r,
            "Avg B": cum_b / r,
        })

    coop_rate_a = (history_a.count("Cooperate") / num_rounds) * 100.0
    coop_rate_b = (history_b.count("Cooperate") / num_rounds) * 100.0

    return {
        "strategy_a": strategy_a_name,
        "strategy_b": strategy_b_name,
        "rounds": rounds_data,
        "total_a": cum_a,
        "total_b": cum_b,
        "avg_a": cum_a / num_rounds,
        "avg_b": cum_b / num_rounds,
        "coop_rate_a": coop_rate_a,
        "coop_rate_b": coop_rate_b,
    }


def run_tournament(num_rounds: int = 50) -> List[Dict[str, Any]]:
    """Run an all-play-all round-robin tournament across all strategies."""
    names = list(STRATEGY_REGISTRY.keys())
    scores = {name: 0.0 for name in names}
    coop_counts = {name: 0 for name in names}
    total_turns = {name: 0 for name in names}

    for i, name_a in enumerate(names):
        for j, name_b in enumerate(names):
            if i <= j:
                res = simulate_ipd_match(name_a, name_b, num_rounds=num_rounds)
                scores[name_a] += res["total_a"]
                scores[name_b] += res["total_b"]
                coop_counts[name_a] += res["rounds_data"] if False else sum(1 for r in res["rounds"] if r["Action A"] == "Cooperate")
                coop_counts[name_b] += sum(1 for r in res["rounds"] if r["Action B"] == "Cooperate")
                total_turns[name_a] += num_rounds
                total_turns[name_b] += num_rounds

    leaderboard = []
    for name in names:
        avg_score = scores[name] / (len(names) * num_rounds)
        coop_pct = (coop_counts[name] / total_turns[name]) * 100.0 if total_turns[name] > 0 else 0.0
        leaderboard.append({
            "Strategy": name,
            "Total Score": scores[name],
            "Avg Score / Turn": round(avg_score, 2),
            "Cooperation Rate": f"{coop_pct:.1f}%",
            "Description": STRATEGY_REGISTRY[name].description,
        })

    leaderboard.sort(key=lambda x: x["Total Score"], reverse=True)
    return leaderboard
