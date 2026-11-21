"""
Unit Test Suite for Strategia Game Theory Engine.
Tests all game solvers, equilibria derivations, tournament simulations,
fair division mechanisms, and curriculum completeness.
"""

import pytest
from core.game_solver import analyze_2x2_game, PRESET_GAMES
from core.iterated_pd import (
    STRATEGY_REGISTRY,
    simulate_ipd_match,
    run_tournament,
    PD_PAYOFFS,
)
from core.cake_cutting import (
    evaluate_homogeneous_cut,
    evaluate_heterogeneous_cut,
)
from core.concepts_data import CONCEPTS_LIST, QUIZ_QUESTIONS


class TestGameSolver:
    def test_prisoners_dilemma(self):
        pd = PRESET_GAMES["Prisoner's Dilemma"]
        res = analyze_2x2_game(pd["payoffs"], pd["row_actions"], pd["col_actions"])

        # Strictly dominant strategy for both should be Confess (idx 1)
        assert res["p1_strict_dom"] == 1
        assert res["p2_strict_dom"] == 1

        # Unique pure Nash equilibrium at (Confess, Confess) -> (1, 1)
        assert len(res["pure_nash"]) == 1
        eq = res["pure_nash"][0]
        assert eq["row_idx"] == 1 and eq["col_idx"] == 1
        assert eq["payoffs"] == (1.0, 1.0)

        # Not zero-sum
        assert not res["is_zero_sum"]

        # Mutual cooperation (3, 3) must be Pareto optimal
        pareto_profiles = [(r, c) for r, c, _, _, _ in res["pareto_optimal"]]
        assert (0, 0) in pareto_profiles

    def test_matching_pennies(self):
        mp = PRESET_GAMES["Matching Pennies"]
        res = analyze_2x2_game(mp["payoffs"], mp["row_actions"], mp["col_actions"])

        # Zero pure Nash equilibria
        assert len(res["pure_nash"]) == 0
        assert res["p1_strict_dom"] is None
        assert res["p2_strict_dom"] is None

        # Zero sum game
        assert res["is_zero_sum"]

        # Unique mixed Nash equilibrium at p=0.5, q=0.5
        assert res["mixed_nash"] is not None
        assert abs(res["mixed_nash"]["p_star"] - 0.5) < 1e-5
        assert abs(res["mixed_nash"]["q_star"] - 0.5) < 1e-5
        assert abs(res["mixed_nash"]["expected_a"] - 0.0) < 1e-5
        assert abs(res["mixed_nash"]["expected_b"] - 0.0) < 1e-5

    def test_battle_of_the_sexes(self):
        bos = PRESET_GAMES["Battle of the Sexes"]
        res = analyze_2x2_game(bos["payoffs"], bos["row_actions"], bos["col_actions"])

        # Two pure Nash equilibria: (Opera, Opera) and (Football, Football)
        assert len(res["pure_nash"]) == 2
        eq_coords = {(e["row_idx"], e["col_idx"]) for e in res["pure_nash"]}
        assert eq_coords == {(0, 0), (1, 1)}

        # Also has an interior mixed equilibrium
        assert res["mixed_nash"] is not None
        assert 0.0 < res["mixed_nash"]["p_star"] < 1.0
        assert 0.0 < res["mixed_nash"]["q_star"] < 1.0

    def test_stag_hunt(self):
        sh = PRESET_GAMES["Stag Hunt (Coordination)"]
        res = analyze_2x2_game(sh["payoffs"], sh["row_actions"], sh["col_actions"])

        # Two pure Nash equilibria: (Stag, Stag) and (Hare, Hare)
        assert len(res["pure_nash"]) == 2
        eq_coords = {(e["row_idx"], e["col_idx"]) for e in res["pure_nash"]}
        assert eq_coords == {(0, 0), (1, 1)}


class TestIteratedPrisonersDilemma:
    def test_tit_for_tat_mutual_cooperation(self):
        res = simulate_ipd_match("Tit-for-Tat", "Tit-for-Tat", num_rounds=20)
        assert res["total_a"] == 20 * 3.0
        assert res["total_b"] == 20 * 3.0
        assert res["coop_rate_a"] == 100.0
        assert res["coop_rate_b"] == 100.0

    def test_tit_for_tat_vs_always_defect(self):
        res = simulate_ipd_match("Tit-for-Tat", "Always Defect", num_rounds=10)
        # Round 1: TFT plays Cooperate, Defect plays Defect -> TFT gets 0, Defect gets 5
        # Rounds 2-10: TFT defects, Defect defects -> each gets 1 per round (9 rounds * 1 = 9)
        # Total TFT: 0 + 9 = 9
        # Total Defect: 5 + 9 = 14
        assert res["total_a"] == 9.0
        assert res["total_b"] == 14.0

    def test_tournament_runs(self):
        leaderboard = run_tournament(num_rounds=10)
        assert len(leaderboard) == len(STRATEGY_REGISTRY)
        # Verify sorted descending
        scores = [entry["Total Score"] for entry in leaderboard]
        assert scores == sorted(scores, reverse=True)


class TestCakeCutting:
    def test_homogeneous_equal_cut(self):
        res = evaluate_homogeneous_cut(50.0)
        assert res["is_proportional"]
        assert res["is_envy_free"]
        assert res["is_equitable"]
        assert res["cutter_share"] == 50.0
        assert res["chooser_share"] == 50.0

    def test_homogeneous_greed_penalty(self):
        # Cutter tries to take 80% on the left
        res = evaluate_homogeneous_cut(80.0, chooser_pick_mode="Rational (Picks Max)")
        # Rational chooser takes the larger (left 80%) piece!
        assert res["chooser_share"] == 80.0
        assert res["cutter_share"] == 20.0
        assert not res["is_proportional"]  # Cutter only gets 20% (< 50%)
        assert res["cutter_envies"]

    def test_heterogeneous_preference_dividend(self):
        # Cutter values left at 80%, Chooser values left at 20%
        # Cut at 50%
        res = evaluate_heterogeneous_cut(50.0, cutter_half1_weight=80.0, chooser_half1_weight=20.0)
        # Cutter gets Left (80% value to cutter) or Right (80% value to chooser on right)
        # Chooser chooses Right piece (which is 80% to chooser!)
        # Cutter is left with Left piece (which is 80% to cutter!)
        assert res["cutter_perceived_val"] == 80.0
        assert res["chooser_perceived_val"] == 80.0
        assert res["total_social_satisfaction"] == 160.0  # > 100%!
        assert res["is_proportional"]
        assert res["is_envy_free"]


class TestCurriculumCompleteness:
    def test_all_15_concepts_present(self):
        assert len(CONCEPTS_LIST) == 15
        for c in CONCEPTS_LIST:
            assert "title" in c and len(c["title"]) > 0
            assert "simple_explanation" in c and len(c["simple_explanation"]) > 30
            assert "practical_example" in c and len(c["practical_example"]) > 30
            assert "math_representation" in c and len(c["math_representation"]) > 20
            assert "real_world_application" in c and len(c["real_world_application"]) > 20

    def test_quiz_questions(self):
        assert len(QUIZ_QUESTIONS) >= 6
        for q in QUIZ_QUESTIONS:
            assert "question" in q
            assert len(q["options"]) == 4
            assert 0 <= q["correct"] < len(q["options"])
            assert "explanation" in q
