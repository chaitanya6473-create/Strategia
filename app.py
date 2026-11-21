"""
Strategia: An Interactive Web-Based Learning Platform for Game Theory and Mechanism Design.
Academic training evaluation project built with Streamlit.
"""

import random
from typing import List, Tuple, Dict, Any

import pandas as pd
import streamlit as st

# Core imports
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

# UI imports
from ui.theme import (
    apply_custom_theme,
    render_hero,
    render_kpi,
    render_feature_card,
    render_html,
)
from ui.matrix_view import render_payoff_matrix
from ui.charts import (
    plot_iterated_pd_history,
    plot_matching_pennies_simulation,
    plot_mixed_strategy_surface,
    plot_mixed_strategy_2d_curves,
    plot_cake_division,
    plot_heterogeneous_cake_densities,
)

# Configure Streamlit page
st.set_page_config(
    page_title="Strategia | Game Theory Learning Hub",
    page_icon="♟️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Apply custom dark SaaS aesthetic
apply_custom_theme()

# ---------------------------- Session State Initialization ---------------------
if "mp_history" not in st.session_state:
    st.session_state.mp_history = []
if "mp_user_score" not in st.session_state:
    st.session_state.mp_user_score = 0
if "mp_ai_score" not in st.session_state:
    st.session_state.mp_ai_score = 0
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}

# --------------------------------- Sidebar ------------------------------------
with st.sidebar:
    render_html(
        """
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 0.5rem;">
            <div style="font-size: 1.8rem;">♟️</div>
            <div>
                <div style="font-size: 1.25rem; font-weight: 800; color: #ffffff; letter-spacing: -0.02em;">STRATEGIA</div>
                <div style="font-size: 0.72rem; color: #38bdf8; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em;">Game Theory & Mechanism Design</div>
            </div>
        </div>
        """
    )
    st.caption("Interactive academic training platform")

    nav_selection = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "⚔️ Prisoner's Dilemma",
            "🪙 Matching Pennies",
            "🧮 Payoff Matrix Analyzer",
            "🍰 Cake-Cutting Simulator",
            "📚 Learn Concepts",
            "ℹ️ About Project",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("**Quick Navigation Guide**")
    render_html(
        """
        <div style="font-size: 0.8rem; color: #94a3b8; line-height: 1.6;">
        • <b>Prisoner's Dilemma</b>: Dominant strategies & Iterated Tournament<br>
        • <b>Matching Pennies</b>: Zero-sum & mixed-strategy equilibrium<br>
        • <b>Matrix Analyzer</b>: Custom 2×2 solver with step-by-step proofs<br>
        • <b>Cake-Cutting</b>: Cut-and-choose & heterogeneous fair division<br>
        • <b>Learn Concepts</b>: 15 Core theories with KaTeX & interactive quiz
        </div>
        """
    )

    st.markdown("---")
    st.caption("Strategia Platform v2.0 | Training Evaluation Project")


# ==============================================================================
# MODULE 0: DASHBOARD
# ==============================================================================
if nav_selection == "🏠 Dashboard":
    render_hero(
        title="Strategia: The Game Theory Learning Hub",
        subtitle="An interactive educational workbench designed to bridge mathematical game theory, strategic equilibrium, and mechanism design through live simulations and visual proofs.",
        badge="Academic Training Platform",
    )

    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_kpi("Core Modules", "5", "Interactive Labs", "Curriculum")
    with col2:
        render_kpi("Classical Games", "7 Presets", "PD, Stag Hunt, Pennies", "Library")
    with col3:
        render_kpi("AI Opponents", "8 Bots", "Tit-for-Tat, Pavlov, etc.", "Tournament")
    with col4:
        render_kpi("Theories Covered", "15 Concepts", "KaTeX Proofs + Quiz", "Knowledge")

    render_html("<div style='height: 1.5rem;'></div>")
    st.subheader("Interactive Learning Modules")

    # Grid of Cards
    c1, c2 = st.columns(2)
    with c1:
        render_feature_card(
            title="Prisoner's Dilemma & Repeated Games",
            description="Explore the tension between individual rationality and collective welfare. Simulate single-shot payoffs or deploy strategies in Axelrod's Iterated Tournament.",
            icon="⚔️",
            badge="Social Dilemma",
            badge_color="rose",
        )
        render_feature_card(
            title="Custom Payoff Matrix Analyzer",
            description="Build any 2×2 strategic-form game or load presets. Automatically computes strictly/weakly dominant strategies, mutual best responses, and pure/mixed Nash equilibria.",
            icon="🧮",
            badge="Equilibrium Solver",
            badge_color="emerald",
        )
        render_feature_card(
            title="Game Theory Concepts & Knowledge Check",
            description="15 structured curricular topics with mathematical definitions, practical examples, KaTeX formulas, and an interactive self-assessment quiz.",
            icon="📚",
            badge="Curriculum",
            badge_color="indigo",
        )

    with c2:
        render_feature_card(
            title="Matching Pennies & Mixed Strategies",
            description="Play against an adaptive AI in a pure zero-sum game. Visualize why predictable strategies are exploited and explore the 3D Minimax expected payoff saddle surface.",
            icon="🪙",
            badge="Zero-Sum Conflict",
            badge_color="cyan",
        )
        render_feature_card(
            title="Cake-Cutting & Fair Division",
            description="Investigate the Cut-and-Choose mechanism. Test homogeneous cake cuts, explore heterogeneous preference dividends (>100% subjective satisfaction), and audit envy-freeness.",
            icon="🍰",
            badge="Mechanism Design",
            badge_color="amber",
        )
        render_feature_card(
            title="Academic Context & Architecture",
            description="Project documentation, mathematical foundations, literature references, and software engineering details from the 4-week training program.",
            icon="ℹ️",
            badge="Documentation",
            badge_color="cyan",
        )

    render_html("<div style='height: 1rem;'></div>")
    st.subheader("Core Strategic Insights Cheat Sheet")
    render_html(
        """
        <div style="background: #111827; border: 1px solid #1f2937; border-radius: 12px; padding: 1.25rem;">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem;">
                <div>
                    <div style="font-weight: 700; color: #38bdf8; margin-bottom: 4px;">⚖️ Nash Equilibrium</div>
                    <div style="font-size: 0.85rem; color: #94a3b8; line-height: 1.5;">
                        A state where no player can unilaterally deviate to increase their payoff. Mutual stability, not necessarily optimal welfare.
                    </div>
                </div>
                <div>
                    <div style="font-weight: 700; color: #34d399; margin-bottom: 4px;">👑 Dominant Strategies</div>
                    <div style="font-size: 0.85rem; color: #94a3b8; line-height: 1.5;">
                        A move that outperforms all other actions regardless of opponent choices. Strictly dominant moves eliminate need for anticipation.
                    </div>
                </div>
                <div>
                    <div style="font-weight: 700; color: #f59e0b; margin-bottom: 4px;">🎲 Mixed Strategy</div>
                    <div style="font-size: 0.85rem; color: #94a3b8; line-height: 1.5;">
                        When no pure equilibrium exists, players randomize probabilities to make opponents indifferent between their choices.
                    </div>
                </div>
                <div>
                    <div style="font-weight: 700; color: #a78bfa; margin-bottom: 4px;">⚙️ Incentive Compatibility</div>
                    <div style="font-size: 0.85rem; color: #94a3b8; line-height: 1.5;">
                        In Mechanism Design, designing rules such that truthful self-interested participation produces the optimal collective outcome.
                    </div>
                </div>
            </div>
        </div>
        """
    )


# ==============================================================================
# MODULE 1: PRISONER'S DILEMMA
# ==============================================================================
elif nav_selection == "⚔️ Prisoner's Dilemma":
    st.header("⚔️ Module 1: Prisoner's Dilemma")
    st.caption("The classical foundation of strategic conflict, Pareto suboptimality, and iterated cooperation.")

    tab1, tab2, tab3 = st.tabs([
        "🎯 Classic Single-Shot Dilemma",
        "🔄 Iterated Tournament Simulator",
        "🏆 Axelrod All-Play-All Arena",
    ])

    with tab1:
        st.markdown(
            """
            Two suspects are arrested for a crime and interrogated in isolated rooms.
            Each player can choose to **Remain Silent (Cooperate)** or **Confess (Defect)**.
            Payoff numbers represent subjective utility points (higher is better).
            """
        )

        col_left, col_right = st.columns([1, 1.2])

        with col_left:
            st.markdown("#### 1. Choose Player Actions")
            action_a = st.radio(
                "Suspect 1 Action (Row Player)",
                ["Remain Silent (Cooperate)", "Confess (Defect)"],
                index=0,
                key="pd_single_a",
            )
            action_b = st.radio(
                "Suspect 2 Action (Column Player)",
                ["Remain Silent (Cooperate)", "Confess (Defect)"],
                index=0,
                key="pd_single_b",
            )

            row_idx = 0 if "Remain Silent" in action_a else 1
            col_idx = 0 if "Remain Silent" in action_b else 1

            pd_payoffs = [
                [(3.0, 3.0), (0.0, 5.0)],
                [(5.0, 0.0), (1.0, 1.0)],
            ]
            p1_payoff, p2_payoff = pd_payoffs[row_idx][col_idx]
            joint_payoff = p1_payoff + p2_payoff

            render_html("<div style='height: 0.5rem;'></div>")
            st.markdown("#### 2. Selected Outcome Metrics")
            m1, m2, m3 = st.columns(3)
            m1.metric("Suspect 1 Utility", f"{p1_payoff:g}")
            m2.metric("Suspect 2 Utility", f"{p2_payoff:g}")
            m3.metric("Joint Social Welfare", f"{joint_payoff:g}")

            if row_idx == 0 and col_idx == 0:
                st.success("🤝 **Mutual Cooperation (3, 3)**: Socially optimal outcome! Total welfare = 6.")
            elif row_idx == 1 and col_idx == 1:
                st.error("⚠️ **Mutual Defection (1, 1)**: Nash Equilibrium! Neither can gain by unilaterally switching, yet total welfare is only 2.")
            elif row_idx == 1 and col_idx == 0:
                st.warning("⚡ **Exploitation (5, 0)**: Suspect 1 confesses (defect) while Suspect 2 remains silent. Suspect 1 gets maximum temptation payoff (5).")
            else:
                st.warning("⚡ **Exploitation (0, 5)**: Suspect 2 confesses (defect) while Suspect 1 remains silent. Suspect 2 gets maximum temptation payoff (5).")

        with col_right:
            st.markdown("#### Interactive Payoff Matrix")
            # Best response mapping:
            # Suspect 1: Confess is best response to Silent (5 > 3) and to Confess (1 > 0)
            # Suspect 2: Confess is best response to Silent (5 > 3) and to Confess (1 > 0)
            a_best_pd = {0: [1], 1: [1]}
            b_best_pd = {0: [1], 1: [1]}

            render_payoff_matrix(
                row_actions=["Remain Silent", "Confess"],
                col_actions=["Remain Silent", "Confess"],
                payoffs=pd_payoffs,
                row_name="Suspect 1",
                col_name="Suspect 2",
                a_best=a_best_pd,
                b_best=b_best_pd,
                selected_cell=(row_idx, col_idx),
                highlight_nash=True,
            )

            render_html(
                """
                <div style="font-size: 0.85rem; color: #94a3b8; background: #0f172a; padding: 12px; border-radius: 8px; border: 1px solid #1e293b;">
                    <b>Matrix Legend:</b><br>
                    • <span class="br-marker">BR₁</span>: Best Response for Suspect 1 along that column.<br>
                    • <span class="br-marker" style="background: rgba(167, 139, 250, 0.2); color: #c4b5fd;">BR₂</span>: Best Response for Suspect 2 along that row.<br>
                    • <span class="badge-emerald">⭐ Nash Equilibrium</span>: Cell where both players play mutual best responses.
                </div>
                """
            )

        st.markdown("---")
        st.subheader("Mathematical and Strategic Analysis")

        col_anal1, col_anal2 = st.columns(2)
        with col_anal1:
            render_html(
                """
                <div class="strategia-card">
                    <h4 style="color: #38bdf8;">1. Dominant Strategy Proof</h4>
                    <p style="font-size: 0.9rem; color: #cbd5e1; line-height: 1.6;">
                    For Suspect 1:
                    <ul>
                        <li>If Suspect 2 plays <i>Remain Silent</i>: Confessing yields <b>5</b> vs 3 (Confess wins).</li>
                        <li>If Suspect 2 plays <i>Confess</i>: Confessing yields <b>1</b> vs 0 (Confess wins).</li>
                    </ul>
                    Because utility of Confess strictly exceeds Remain Silent for <b>all</b> opponent actions, 
                    <b>Confess is a strictly dominant strategy</b>. By symmetry, Confess is also strictly dominant for Suspect 2.
                    </p>
                </div>
                """
            )

        with col_anal2:
            render_html(
                """
                <div class="strategia-card">
                    <h4 style="color: #f43f5e;">2. The Core Paradox (Nash vs Pareto)</h4>
                    <p style="font-size: 0.9rem; color: #cbd5e1; line-height: 1.6;">
                    The unique Nash Equilibrium is <b>(Confess, Confess)</b> with payoff <b>(1, 1)</b>.<br>
                    However, the outcome <b>(Remain Silent, Remain Silent)</b> yields <b>(3, 3)</b>, strictly better for both players!<br>
                    <b>Key Takeaway:</b> Individual rational self-interest does not guarantee collective welfare. 
                    Without binding contracts or repeated interaction, rational actors trap themselves in suboptimal equilibria.
                    </p>
                </div>
                """
            )

    # Tab 2: Iterated PD
    with tab2:
        st.markdown(
            """
            In an **Iterated Prisoner's Dilemma (IPD)**, players face each other over multiple consecutive rounds.
            Past actions are remembered, creating the shadow of the future. Cooperation can now emerge through reciprocity!
            """
        )

        c_strat1, c_strat2, c_rounds, c_noise = st.columns(4)
        with c_strat1:
            strat_a_select = st.selectbox(
                "Player 1 Strategy",
                list(STRATEGY_REGISTRY.keys()),
                index=0,
                key="ipd_strat_a",
            )
        with c_strat2:
            strat_b_select = st.selectbox(
                "Player 2 Strategy",
                list(STRATEGY_REGISTRY.keys()),
                index=2,  # Always Defect
                key="ipd_strat_b",
            )
        with c_rounds:
            num_rounds_slider = st.slider("Rounds to Simulate", min_value=10, max_value=150, value=40, step=5)
        with c_noise:
            noise_slider = st.slider("Noise Rate (Trembling Hand)", min_value=0.0, max_value=0.20, value=0.0, step=0.02, help="Probability of accidental misimplementation")

        strat_a_obj = STRATEGY_REGISTRY[strat_a_select]
        strat_b_obj = STRATEGY_REGISTRY[strat_b_select]

        st.info(f"**Player 1 ({strat_a_select})**: {strat_a_obj.description}  \n**Player 2 ({strat_b_select})**: {strat_b_obj.description}")

        if st.button("🚀 Run Iterated Simulation", key="btn_run_ipd"):
            sim_res = simulate_ipd_match(strat_a_select, strat_b_select, num_rounds=num_rounds_slider, noise_rate=noise_slider)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric(f"{strat_a_select} Total", f"{sim_res['total_a']:.0f} pts", f"Avg: {sim_res['avg_a']:.2f}")
            m2.metric(f"{strat_b_select} Total", f"{sim_res['total_b']:.0f} pts", f"Avg: {sim_res['avg_b']:.2f}")
            m3.metric(f"{strat_a_select} Cooperation", f"{sim_res['coop_rate_a']:.1f}%")
            m4.metric(f"{strat_b_select} Cooperation", f"{sim_res['coop_rate_b']:.1f}%")

            # Plotly Charts
            fig = plot_iterated_pd_history(sim_res["rounds"], strat_a_select, strat_b_select)
            st.plotly_chart(fig, width="stretch")

            with st.expander("Detailed Round-by-Round Log"):
                df_rounds = pd.DataFrame(sim_res["rounds"])
                st.dataframe(df_rounds, width="stretch", hide_index=True)

    # Tab 3: Axelrod Arena
    with tab3:
        st.markdown(
            """
            In 1980, political scientist Robert Axelrod hosted his famous computer tournaments.
            Programs written by economists, mathematicians, and psychologists competed round-robin in an Iterated Prisoner's Dilemma.
            """
        )
        t_rounds = st.slider("Rounds per Head-to-Head Matchup", min_value=10, max_value=100, value=30, step=10, key="axelrod_rounds")

        if st.button("🏆 Execute Full Round-Robin Tournament", key="btn_run_tournament"):
            with st.spinner("Simulating all pairwise matchups across 8 strategies..."):
                leaderboard = run_tournament(num_rounds=t_rounds)
                st.success("Tournament Complete! Results below:")

                df_lb = pd.DataFrame(leaderboard)
                st.dataframe(
                    df_lb[["Strategy", "Total Score", "Avg Score / Turn", "Cooperation Rate", "Description"]],
                    width="stretch",
                    hide_index=True,
                )

                render_html(
                    """
                    <div class="strategia-card" style="margin-top: 1rem;">
                        <h4 style="color: #38bdf8;">Why Tit-for-Tat Won: The Four Core Traits</h4>
                        <ol style="font-size: 0.9rem; color: #cbd5e1; line-height: 1.7;">
                            <li><b>Nice</b>: Never defects first. It never initiates unprovoked conflict.</li>
                            <li><b>Retaliatory</b>: Retaliates immediately when wronged, preventing exploitation by bullies.</li>
                            <li><b>Forgiving</b>: As soon as the opponent returns to cooperation, it immediately resumes cooperation.</li>
                            <li><b>Clear / Transparent</b>: Extremely simple and predictable, allowing opponents to quickly learn that cooperation pays.</li>
                        </ol>
                    </div>
                    """
                )


# ==============================================================================
# MODULE 2: MATCHING PENNIES
# ==============================================================================
elif nav_selection == "🪙 Matching Pennies":
    st.header("🪙 Module 2: Matching Pennies & Zero-Sum Games")
    st.caption("Pure conflict, absence of pure Nash equilibria, and the mathematical necessity of mixed strategies.")

    tab_game, tab_theory, tab_mc = st.tabs([
        "🎮 Play Human vs AI",
        "📐 Mixed Strategy & 3D Expected Payoff",
        "📊 Monte Carlo Zero-Sum Convergence",
    ])

    with tab_game:
        st.markdown(
            r"""
            **Rules**: Both players secretly choose **Heads** or **Tails**.
            - If choices **match** (HH or TT): **Player 1 (Matcher)** wins (+1 for P1, -1 for P2).
            - If choices **differ** (HT or TH): **Player 2 (Mismatcher)** wins (-1 for P1, +1 for P2).
            - Sum of payoffs is **always zero**: \( u_1 + u_2 = 0 \).
            """
        )

        col_g1, col_g2 = st.columns([1, 1.2])

        with col_g1:
            st.markdown("#### 1. Choose Your Role & Play")
            user_role = st.selectbox(
                "Your Role",
                ["Player 1 (Matcher - You want coins to MATCH)", "Player 2 (Mismatcher - You want coins to DIFFER)"],
                index=0,
            )
            ai_mode = st.selectbox(
                "AI Opponent Intelligence",
                [
                    "Pattern-Tracking Exploiter (Tracks your habits)",
                    "Minimax Equilibrium AI (Pure 50/50 Random)",
                    "Biased Predictable AI (Prefers Heads 75%)",
                ],
                index=0,
            )

            st.markdown("##### Make your choice:")
            col_b1, col_b2 = st.columns(2)
            user_choice = None
            if col_b1.button("🪙 Choose HEADS", width="stretch"):
                user_choice = "Heads"
            if col_b2.button("🪙 Choose TAILS", width="stretch"):
                user_choice = "Tails"

            if user_choice:
                # Determine AI move
                if ai_mode == "Minimax Equilibrium AI (Pure 50/50 Random)":
                    ai_choice = random.choice(["Heads", "Tails"])
                elif ai_mode == "Biased Predictable AI (Prefers Heads 75%)":
                    ai_choice = "Heads" if random.random() < 0.75 else "Tails"
                else:  # Pattern Tracker
                    # Look at user's recent history
                    if len(st.session_state.mp_history) < 2:
                        ai_choice = random.choice(["Heads", "Tails"])
                    else:
                        heads_count = sum(1 for r in st.session_state.mp_history if r["User Choice"] == "Heads")
                        prob_heads = heads_count / len(st.session_state.mp_history)
                        user_is_matcher = "Player 1" in user_role
                        if user_is_matcher:
                            # AI is Mismatcher, wants DIFFER. If user likely plays Heads, AI plays Tails!
                            predicted_user = "Heads" if prob_heads >= 0.5 else "Tails"
                            ai_choice = "Tails" if predicted_user == "Heads" else "Heads"
                        else:
                            # AI is Matcher, wants MATCH. If user likely plays Heads, AI plays Heads!
                            predicted_user = "Heads" if prob_heads >= 0.5 else "Tails"
                            ai_choice = predicted_user

                # Calculate payoffs
                is_match = (user_choice == ai_choice)
                user_is_matcher = "Player 1" in user_role

                if user_is_matcher:
                    u_pay = 1 if is_match else -1
                    ai_pay = -1 if is_match else 1
                else:
                    u_pay = -1 if is_match else 1
                    ai_pay = 1 if is_match else -1

                st.session_state.mp_user_score += u_pay
                st.session_state.mp_ai_score += ai_pay
                st.session_state.mp_history.append({
                    "Round": len(st.session_state.mp_history) + 1,
                    "User Choice": user_choice,
                    "AI Choice": ai_choice,
                    "Outcome": "Match" if is_match else "Mismatch",
                    "User Payoff": u_pay,
                    "AI Payoff": ai_pay,
                })

                if u_pay > 0:
                    st.success(f"🎉 **You Won!** You: {user_choice} | AI: {ai_choice} (+1 point)")
                else:
                    st.error(f"💥 **AI Won!** You: {user_choice} | AI: {ai_choice} (-1 point)")

            if st.button("🔄 Reset Scoreboard", key="btn_reset_mp"):
                st.session_state.mp_history = []
                st.session_state.mp_user_score = 0
                st.session_state.mp_ai_score = 0
                st.rerun()

        with col_g2:
            st.markdown("#### Live Scoreboard & Diagnostics")
            k1, k2, k3 = st.columns(3)
            k1.metric("Your Score", f"{st.session_state.mp_user_score:+d}")
            k2.metric("AI Score", f"{st.session_state.mp_ai_score:+d}")
            total_r = len(st.session_state.mp_history)
            user_wins = sum(1 for r in st.session_state.mp_history if r["User Payoff"] > 0)
            win_pct = (user_wins / total_r * 100) if total_r > 0 else 0.0
            k3.metric("Your Win Rate", f"{win_pct:.1f}%", f"{total_r} rounds")

            # Display Payoff Matrix
            mp_payoffs = [
                [(1.0, -1.0), (-1.0, 1.0)],
                [(-1.0, 1.0), (1.0, -1.0)],
            ]
            render_payoff_matrix(
                row_actions=["Heads", "Tails"],
                col_actions=["Heads", "Tails"],
                payoffs=mp_payoffs,
                row_name="Player 1 (Matcher)",
                col_name="Player 2 (Mismatcher)",
                highlight_nash=False,
            )

            render_html(
                """
                <div style="font-size: 0.85rem; color: #94a3b8; background: #0f172a; padding: 10px; border-radius: 8px;">
                    <b>Why Predictability Loses:</b> If you play Heads even slightly more often than 50%, an adaptive AI immediately exploits you by choosing Tails (if it wants mismatch). The ONLY bulletproof defense is randomizing at exactly 50%.
                </div>
                """
            )

    with tab_theory:
        st.markdown(
            """
            ### Mathematical Theory: Mixed-Strategy Nash Equilibrium
            Because any deterministic strategy can be anticipated and countered, Matching Pennies has **no pure-strategy Nash equilibrium**.
            Instead, players must randomize.
            """
        )

        st.markdown(
            r"""
            Let:
            - $p = P(\text{Player 1 chooses Heads})$
            - $q = P(\text{Player 2 chooses Heads})$

            Player 1's expected payoff is:
            $$E_1(p, q) = p \cdot [ q(1) + (1-q)(-1) ] + (1-p) \cdot [ q(-1) + (1-q)(1) ] = (2p - 1)(2q - 1)$$

            Notice the remarkable algebraic structure:
            - If Player 2 sets $q = 0.5$, then $(2q - 1) = 0$, so **$E_1(p, 0.5) = 0$ for ANY choice of $p$!**
            - Player 1 becomes completely powerless to exploit Player 2.
            - Likewise, if Player 1 sets $p = 0.5$, Player 2's expected payoff is strictly 0.
            - Therefore, the unique Nash Equilibrium is $(p^* = 0.5, q^* = 0.5)$.
            """
        )

        c_t1, c_t2 = st.columns([1, 1.2])
        with c_t1:
            st.markdown("#### Interactive 2D Payoff Explorer")
            test_q = st.slider("Set Opponent's Pr(Heads) [q]", min_value=0.0, max_value=1.0, value=0.70, step=0.05)
            fig_2d = plot_mixed_strategy_2d_curves(test_q)
            st.plotly_chart(fig_2d, width="stretch")

            if abs(test_q - 0.5) < 1e-4:
                st.success("✅ **Opponent is playing Minimax (q=0.5)**: Your expected payoff line is completely flat at 0. You cannot gain by switching!")
            elif test_q > 0.5:
                st.warning(f"⚡ Opponent plays Heads too often (q={test_q:.2f}). Your best response is p=1.0 (always Heads), earning E = +{(2*test_q - 1):.2f}!")
            else:
                st.warning(f"⚡ Opponent plays Tails too often (q={test_q:.2f}). Your best response is p=0.0 (always Tails), earning E = +{(1 - 2*test_q):.2f}!")

        with c_t2:
            st.markdown("#### 3D Minimax Saddle Surface")
            fig_3d = plot_mixed_strategy_surface()
            st.plotly_chart(fig_3d, width="stretch")

    with tab_mc:
        st.markdown("### Monte Carlo Zero-Sum Convergence Simulation")
        st.markdown(
            "Simulate hundreds of rounds of two players choosing coins independently to witness the Law of Large Numbers "
            "and the zero-sum balance property in real time."
        )

        c_mc1, c_mc2 = st.columns(2)
        with c_mc1:
            p1_bias = st.slider("Player 1 Pr(Heads)", 0.1, 0.9, 0.5, 0.05, key="mc_p1_bias")
        with c_mc2:
            p2_bias = st.slider("Player 2 Pr(Heads)", 0.1, 0.9, 0.5, 0.05, key="mc_p2_bias")

        num_mc_rounds = st.slider("Number of Simulation Rounds", 50, 1000, 200, 50, key="mc_rounds")

        if st.button("🎲 Run Monte Carlo Simulation", key="btn_mc_run"):
            rounds_mc = []
            cum_p1 = 0
            cum_p2 = 0
            p1_heads_cnt = 0
            p2_heads_cnt = 0

            for r in range(1, num_mc_rounds + 1):
                c1 = "Heads" if random.random() < p1_bias else "Tails"
                c2 = "Heads" if random.random() < p2_bias else "Tails"
                if c1 == "Heads": p1_heads_cnt += 1
                if c2 == "Heads": p2_heads_cnt += 1

                p1_pay = 1 if c1 == c2 else -1
                p2_pay = -p1_pay
                cum_p1 += p1_pay
                cum_p2 += p2_pay

                rounds_mc.append({
                    "Round": r,
                    "P1": c1,
                    "P2": c2,
                    "Cumulative A": cum_p1,
                    "Cumulative B": cum_p2,
                })

            km1, km2, km3, km4 = st.columns(4)
            km1.metric("Final P1 Score", f"{cum_p1:+d}")
            km2.metric("Final P2 Score", f"{cum_p2:+d}")
            km3.metric("P1 Heads Observed", f"{(p1_heads_cnt/num_mc_rounds*100):.1f}%")
            km4.metric("P2 Heads Observed", f"{(p2_heads_cnt/num_mc_rounds*100):.1f}%")

            fig_mc = plot_matching_pennies_simulation(rounds_mc)
            st.plotly_chart(fig_mc, width="stretch")


# ==============================================================================
# MODULE 3: PAYOFF MATRIX ANALYZER
# ==============================================================================
elif nav_selection == "🧮 Payoff Matrix Analyzer":
    st.header("🧮 Module 3: Payoff Matrix Analyzer")
    st.caption("Customizable 2×2 game theory engine: strict/weak dominance, mutual best responses, pure & mixed Nash solver.")

    st.markdown("#### 1. Load a Classic Preset or Design a Custom Game")
    preset_choice = st.selectbox(
        "Select Game Preset",
        ["Custom Game"] + list(PRESET_GAMES.keys()),
        index=1,  # Prisoner's Dilemma
    )

    if preset_choice != "Custom Game":
        preset_info = PRESET_GAMES[preset_choice]
        st.info(f"**{preset_choice}** ({preset_info['category']}): {preset_info['description']}")
        default_r_name = preset_info["row_name"]
        default_c_name = preset_info["col_name"]
        default_r_acts = preset_info["row_actions"]
        default_c_acts = preset_info["col_actions"]
        default_vals = preset_info["payoffs"]
    else:
        default_r_name = "Player 1"
        default_c_name = "Player 2"
        default_r_acts = ["Strategy A1", "Strategy A2"]
        default_c_acts = ["Strategy B1", "Strategy B2"]
        default_vals = [[(3.0, 3.0), (0.0, 5.0)], [(5.0, 0.0), (1.0, 1.0)]]

    col_cfg1, col_cfg2 = st.columns(2)
    with col_cfg1:
        row_player_name = st.text_input("Row Player Name", default_r_name)
        row_act_0 = st.text_input("Row Strategy 1", default_r_acts[0])
        row_act_1 = st.text_input("Row Strategy 2", default_r_acts[1])
    with col_cfg2:
        col_player_name = st.text_input("Column Player Name", default_c_name)
        col_act_0 = st.text_input("Column Strategy 1", default_c_acts[0])
        col_act_1 = st.text_input("Column Strategy 2", default_c_acts[1])

    st.markdown("#### 2. Configure Cell Payoffs (u₁, u₂)")
    st.caption("Format: Player 1 (Row) payoff, Player 2 (Column) payoff")

    c_cell00, c_cell01 = st.columns(2)
    with c_cell00:
        st.markdown(f"**({row_act_0}, {col_act_0})**")
        p00_a = st.number_input(f"{row_player_name} Payoff [0,0]", value=float(default_vals[0][0][0]), step=1.0, key="p00_a")
        p00_b = st.number_input(f"{col_player_name} Payoff [0,0]", value=float(default_vals[0][0][1]), step=1.0, key="p00_b")

    with c_cell01:
        st.markdown(f"**({row_act_0}, {col_act_1})**")
        p01_a = st.number_input(f"{row_player_name} Payoff [0,1]", value=float(default_vals[0][1][0]), step=1.0, key="p01_a")
        p01_b = st.number_input(f"{col_player_name} Payoff [0,1]", value=float(default_vals[0][1][1]), step=1.0, key="p01_b")

    c_cell10, c_cell11 = st.columns(2)
    with c_cell10:
        st.markdown(f"**({row_act_1}, {col_act_0})**")
        p10_a = st.number_input(f"{row_player_name} Payoff [1,0]", value=float(default_vals[1][0][0]), step=1.0, key="p10_a")
        p10_b = st.number_input(f"{col_player_name} Payoff [1,0]", value=float(default_vals[1][0][1]), step=1.0, key="p10_b")

    with c_cell11:
        st.markdown(f"**({row_act_1}, {col_act_1})**")
        p11_a = st.number_input(f"{row_player_name} Payoff [1,1]", value=float(default_vals[1][1][0]), step=1.0, key="p11_a")
        p11_b = st.number_input(f"{col_player_name} Payoff [1,1]", value=float(default_vals[1][1][1]), step=1.0, key="p11_b")

    custom_matrix = [
        [(p00_a, p00_b), (p01_a, p01_b)],
        [(p10_a, p10_b), (p11_a, p11_b)],
    ]
    row_actions_list = [row_act_0, row_act_1]
    col_actions_list = [col_act_0, col_act_1]

    # Perform Analysis
    analysis = analyze_2x2_game(
        custom_matrix,
        row_actions_list,
        col_actions_list,
        row_name=row_player_name,
        col_name=col_player_name,
    )

    st.markdown("---")
    st.subheader("3. Visual Payoff Matrix & Equilibrium Diagnostics")

    col_mat, col_sol = st.columns([1.1, 1])

    with col_mat:
        render_payoff_matrix(
            row_actions=row_actions_list,
            col_actions=col_actions_list,
            payoffs=custom_matrix,
            row_name=row_player_name,
            col_name=col_player_name,
            a_best=analysis["a_best"],
            b_best=analysis["b_best"],
            highlight_nash=True,
        )

        if analysis["is_zero_sum"]:
            st.info("ℹ️ **Zero-Sum Detected**: The sum of payoffs in every cell equals 0.")

    with col_sol:
        st.markdown("#### Solution Summary")

        # Dominant Strategies
        st.markdown("**Dominant Strategies:**")
        if analysis["p1_strict_dom"] is not None:
            st.success(f"• **{row_player_name}**: '{row_actions_list[analysis['p1_strict_dom']]}' is **strictly dominant**.")
        elif analysis["p1_weak_dom"] is not None:
            st.info(f"• **{row_player_name}**: '{row_actions_list[analysis['p1_weak_dom']]}' is **weakly dominant**.")
        else:
            st.write(f"• **{row_player_name}**: No dominant strategy exists.")

        if analysis["p2_strict_dom"] is not None:
            st.success(f"• **{col_player_name}**: '{col_actions_list[analysis['p2_strict_dom']]}' is **strictly dominant**.")
        elif analysis["p2_weak_dom"] is not None:
            st.info(f"• **{col_player_name}**: '{col_actions_list[analysis['p2_weak_dom']]}' is **weakly dominant**.")
        else:
            st.write(f"• **{col_player_name}**: No dominant strategy exists.")

        # Pure Nash Equilibria
        st.markdown("**Pure-Strategy Nash Equilibria:**")
        if analysis["pure_nash"]:
            for eq in analysis["pure_nash"]:
                st.success(
                    f"⭐ Profile **({eq['row_action']}, {eq['col_action']})** with payoffs "
                    f"**({eq['payoffs'][0]:g}, {eq['payoffs'][1]:g})**"
                )
        else:
            st.warning("⚠️ No pure-strategy Nash equilibrium exists in this game.")

        # Mixed Nash Equilibrium
        st.markdown("**Mixed-Strategy Nash Equilibrium:**")
        if analysis["mixed_nash"]:
            mn = analysis["mixed_nash"]
            st.info(
                f"🎲 **Mixed Equilibrium Found:**  \n"
                f"• {row_player_name}: Pr('{row_actions_list[0]}') = **{mn['p_star']:.3f}**, Pr('{row_actions_list[1]}') = **{1.0 - mn['p_star']:.3f}**  \n"
                f"• {col_player_name}: Pr('{col_actions_list[0]}') = **{mn['q_star']:.3f}**, Pr('{col_actions_list[1]}') = **{1.0 - mn['q_star']:.3f}**  \n"
                f"• Expected Utilities: {row_player_name} = **{mn['expected_a']:.3f}**, {col_player_name} = **{mn['expected_b']:.3f}**"
            )
        else:
            if analysis["pure_nash"]:
                st.write("Game is resolved via pure strategies (or degenerate boundary mixture).")
            else:
                st.write("No strictly mixed interior equilibrium exists.")

    # Step-by-step reasoning expander
    with st.expander("🔍 Step-by-Step Mathematical Derivation & Proofs", expanded=True):
        st.markdown("#### Best Response Correspondences")
        for exp in analysis["explanations"]:
            st.markdown(f"- {exp}")

        render_html("<div style='height: 0.5rem;'></div>")
        st.markdown("#### Pareto Optimality Analysis")
        po_str = ", ".join([f"({r}, {c}) with payoffs ({u[0]:g}, {u[1]:g})" for _, _, r, c, u in analysis["pareto_optimal"]])
        st.write(f"Pareto optimal outcome(s): **{po_str}**")

        if analysis["mixed_nash"]:
            mn = analysis["mixed_nash"]
            st.markdown("#### Mixed Strategy Indifference Equation Derivation")
            st.markdown(
                f"""
                To find the mixed equilibrium, each player chooses probabilities to make the opponent indifferent:
                - For {col_player_name} to be indifferent, {row_player_name}'s mixing probability $p$ satisfies:
                  $$p^* = \\frac{{B_{{22}} - B_{{21}}}}{{\\Delta_B}} = {mn['p_formula']}$$
                - For {row_player_name} to be indifferent, {col_player_name}'s mixing probability $q$ satisfies:
                  $$q^* = \\frac{{A_{{22}} - A_{{01}}}}{{\\Delta_A}} = {mn['q_formula']}$$
                """
            )


# ==============================================================================
# MODULE 4: CAKE-CUTTING SIMULATOR
# ==============================================================================
elif nav_selection == "🍰 Cake-Cutting Simulator":
    st.header("🍰 Module 4: Cake-Cutting Problem & Fair Division")
    st.caption("Cut-and-Choose mechanism design: proportionality, envy-freeness, and preference dividends.")

    tab_cut1, tab_cut2, tab_cut3 = st.tabs([
        "🎂 Homogeneous Cake (Cut-and-Choose)",
        "🍓 Heterogeneous Preferences (Social Surplus)",
        "📜 Mechanism Design Axioms",
    ])

    with tab_cut1:
        st.markdown(
            """
            The classic **Cut-and-Choose** protocol:
            - **Participant 1 (Cutter)** cuts the cake into two pieces: Left and Right.
            - **Participant 2 (Chooser)** chooses their preferred piece first.
            - The Cutter takes whichever piece remains.
            """
        )

        c_ck1, c_ck2 = st.columns([1, 1.2])

        with c_ck1:
            st.markdown("#### 1. Set the Cut Position")
            cut_pos = st.slider(
                "Cutter's Cut Position (%)",
                min_value=1.0,
                max_value=99.0,
                value=50.0,
                step=1.0,
                help="Position from 0% (left edge) to 100% (right edge)",
            )
            chooser_mode = st.radio(
                "Chooser Decision Model",
                ["Rational (Picks Max)", "Forced Left", "Forced Right"],
                horizontal=True,
            )

            res_homo = evaluate_homogeneous_cut(cut_pos, chooser_pick_mode=chooser_mode)

            st.markdown("#### 2. Division Outcome")
            k_c1, k_c2 = st.columns(2)
            k_c1.metric("Chooser Receives", f"{res_homo['chooser_share']:.1f}%", f"{res_homo['chooser_piece']}")
            k_c2.metric("Cutter Receives", f"{res_homo['cutter_share']:.1f}%", f"{res_homo['cutter_piece']}")

            st.markdown("#### 3. Fairness Audit")
            f1, f2, f3 = st.columns(3)
            f1.markdown(f"**Proportional:** {'✅ Yes' if res_homo['is_proportional'] else '❌ No'}")
            f2.markdown(f"**Envy-Free:** {'✅ Yes' if res_homo['is_envy_free'] else '❌ No'}")
            f3.markdown(f"**Equitable:** {'✅ Yes' if res_homo['is_equitable'] else '❌ No'}")

        with c_ck2:
            st.markdown("#### Visual Cake Partition")
            fig_cake = plot_cake_division(
                res_homo["cut_position"],
                res_homo["chooser_piece"],
                res_homo["cutter_share"],
                res_homo["chooser_share"],
            )
            st.plotly_chart(fig_cake, width="stretch")

            render_html(
                f"""
                <div class="strategia-card">
                    <h4 style="color: #38bdf8;">Strategic Lesson</h4>
                    <p style="font-size: 0.92rem; color: #cbd5e1; line-height: 1.6;">
                    {res_homo['strategic_summary']}
                    </p>
                </div>
                """
            )

    with tab_cut2:
        st.markdown(
            """
            ### Heterogeneous Cake: The Magic of Mechanism Design
            Real resources are not uniform! Suppose the left half of the cake $[0, 50]$ is **Chocolate** and the right half $[50, 100]$ is **Strawberry**.
            If Cutter prefers Chocolate and Chooser prefers Strawberry, Cut-and-Choose produces a **positive-sum dividend** where
            **both participants subjectively feel they received MORE than half of the cake!**
            """
        )

        c_w1, c_w2, c_w3 = st.columns(3)
        with c_w1:
            w_cutter = st.slider("Cutter's Value on Chocolate (Left)", 10.0, 90.0, 75.0, 5.0, help="% of Cutter's total value placed on left 50%")
        with c_w2:
            w_chooser = st.slider("Chooser's Value on Chocolate (Left)", 10.0, 90.0, 25.0, 5.0, help="% of Chooser's total value placed on left 50%")
        with c_w3:
            cut_pos_het = st.slider("Cutter's Cut Position (%)", 10.0, 90.0, 50.0, 2.0, key="cut_pos_het")

        res_het = evaluate_heterogeneous_cut(cut_pos_het, cutter_half1_weight=w_cutter, chooser_half1_weight=w_chooser)

        m_h1, m_h2, m_h3 = st.columns(3)
        m_h1.metric("Cutter Perceived Value", f"{res_het['cutter_perceived_val']:.1f}%", "Out of 100% subjective")
        m_h2.metric("Chooser Perceived Value", f"{res_het['chooser_perceived_val']:.1f}%", f"Picked {res_het['chooser_picked']}")
        m_h3.metric("Total Social Surplus", f"{res_het['total_social_satisfaction']:.1f}%", "Sum of subjective utilities")

        fig_dens = plot_heterogeneous_cake_densities(cut_pos_het, w_cutter, w_chooser)
        st.plotly_chart(fig_dens, width="stretch")

        if res_het["total_social_satisfaction"] > 100.0:
            st.success(
                f"🎉 **Positive-Sum Mechanism Design Outcome!**  \n"
                f"Total satisfaction is **{res_het['total_social_satisfaction']:.1f}% > 100%**! "
                f"Because preferences differed, both Cutter ({res_het['cutter_perceived_val']:.1f}%) and Chooser ({res_het['chooser_perceived_val']:.1f}%) "
                f"secured their favored topping, achieving an envy-free division that strictly beats uniform 50/50!"
            )

    with tab_cut3:
        st.markdown(
            """
            ### Mechanism Design Axioms in Fair Division
            Formal mechanism design evaluates resource allocation protocols against mathematical axioms:
            """
        )

        c_ax1, c_ax2 = st.columns(2)
        with c_ax1:
            render_html(
                """
                <div class="strategia-card">
                    <h4 style="color: #38bdf8;">1. Proportionality</h4>
                    <p style="font-size: 0.88rem; color: #cbd5e1; line-height: 1.5;">
                    Each of the n players receives a piece that they value at least at 1/n of the total cake value (at least 50% for 2 players).
                    </p>
                </div>
                <div class="strategia-card">
                    <h4 style="color: #34d399;">2. Envy-Freeness</h4>
                    <p style="font-size: 0.88rem; color: #cbd5e1; line-height: 1.5;">
                    No player would prefer to trade their slice for any other player's slice. Every envy-free allocation is proportional for 2 players.
                    </p>
                </div>
                """
            )

        with c_ax2:
            render_html(
                """
                <div class="strategia-card">
                    <h4 style="color: #f59e0b;">3. Equitability</h4>
                    <p style="font-size: 0.88rem; color: #cbd5e1; line-height: 1.5;">
                    Both players receive identical subjective happiness from their respective pieces (V1 = V2).
                    </p>
                </div>
                <div class="strategia-card">
                    <h4 style="color: #a78bfa;">4. Strategy-Proofness (Incentive Compatibility)</h4>
                    <p style="font-size: 0.88rem; color: #cbd5e1; line-height: 1.5;">
                    Truthful disclosure of preferences is a dominant strategy.
                    Under Cut-and-Choose, picking the larger piece is dominant for Chooser,
                    and cutting at one's true median is maximin for Cutter.
                    </p>
                </div>
                """
            )


# ==============================================================================
# MODULE 5: GAME THEORY CONCEPTS & KNOWLEDGE CHECK
# ==============================================================================
elif nav_selection == "📚 Learn Concepts":
    st.header("📚 Module 5: Game Theory & Mechanism Design Concepts")
    st.caption("A structured curriculum of 15 foundational concepts, formulas, real-world case studies, and an interactive quiz.")

    tab_learn, tab_quiz = st.tabs(["📖 Concepts Library", "📝 Knowledge Check Quiz"])

    with tab_learn:
        c_filter1, c_filter2 = st.columns([1, 2])
        with c_filter1:
            categories = ["All Categories"] + sorted(list(set(c["category"] for c in CONCEPTS_LIST)))
            selected_cat = st.selectbox("Filter by Category", categories)
        with c_filter2:
            search_query = st.text_input("🔍 Search Concept Name or Keywords", "")

        filtered_concepts = CONCEPTS_LIST
        if selected_cat != "All Categories":
            filtered_concepts = [c for c in filtered_concepts if c["category"] == selected_cat]
        if search_query.strip():
            q = search_query.strip().lower()
            filtered_concepts = [
                c for c in filtered_concepts
                if q in c["title"].lower() or q in c["summary"].lower() or q in c["simple_explanation"].lower()
            ]

        st.caption(f"Showing {len(filtered_concepts)} of {len(CONCEPTS_LIST)} concepts")

        for concept in filtered_concepts:
            with st.expander(f"{concept['icon']} {concept['title']} [{concept['badge']}]", expanded=False):
                st.markdown(f"**Category:** `{concept['category']}`")
                st.markdown(f"_{concept['summary']}_")
                st.markdown("---")

                c_exp1, c_exp2 = st.columns(2)
                with c_exp1:
                    st.markdown("#### 1. Intuitive Explanation")
                    st.markdown(concept["simple_explanation"])

                    st.markdown("#### 2. Practical Example")
                    st.markdown(concept["practical_example"])

                with c_exp2:
                    st.markdown("#### 3. Mathematical Representation")
                    st.markdown(concept["math_representation"])

                    st.markdown("#### 4. Real-World Applications")
                    st.markdown(f"• {concept['real_world_application']}")

    with tab_quiz:
        st.markdown("### Interactive Self-Assessment Checkpoint")
        st.write("Test your understanding of Game Theory and Mechanism Design principles covered in the training program.")

        user_responses = {}
        for idx, q in enumerate(QUIZ_QUESTIONS):
            st.markdown(f"**Question {idx + 1}: {q['question']}**")
            user_responses[idx] = st.radio(
                f"Select your answer for Q{idx + 1}:",
                q["options"],
                key=f"quiz_q_{idx}",
                index=None,
            )
            render_html("<div style='height: 0.5rem;'></div>")

        if st.button("Submit Assessment & Grade", key="btn_grade_quiz"):
            st.session_state.quiz_submitted = True
            st.session_state.quiz_answers = user_responses

        if st.session_state.quiz_submitted:
            score = 0
            st.markdown("---")
            st.subheader("Quiz Results & Feedback")

            for idx, q in enumerate(QUIZ_QUESTIONS):
                chosen = st.session_state.quiz_answers.get(idx)
                correct_option = q["options"][q["correct"]]

                if chosen == correct_option:
                    score += 1
                    st.success(f"✅ **Question {idx + 1}: Correct!** ({chosen})  \n_{q['explanation']}_")
                else:
                    st.error(f"❌ **Question {idx + 1}: Incorrect.**  \nYour choice: `{chosen}`  \nCorrect answer: **{correct_option}**  \n_{q['explanation']}_")

            total_q = len(QUIZ_QUESTIONS)
            pct = (score / total_q) * 100
            st.markdown("### Final Score")
            render_kpi("Assessment Score", f"{score} / {total_q}", f"{pct:.0f}% Mastery", "Evaluation")


# ==============================================================================
# MODULE 6: ABOUT PROJECT
# ==============================================================================
elif nav_selection == "ℹ️ About Project":
    st.header("ℹ️ About Strategia")
    st.caption("Training evaluation project: Game Theory & Mechanism Design.")

    st.markdown(
        """
        ### Project Overview & Evaluation Scope
        **Strategia: An Interactive Web-Based Learning Platform for Game Theory and Mechanism Design** 
        was developed as the capstone evaluation project for an intensive four-week Game Theory and Mechanism Design training program.

        Instead of learning game theory exclusively through abstract mathematical proofs and static payoff matrices, 
        Strategia enables students, researchers, and practitioners to interactively explore:
        1. How individual rational incentives diverge from collective social welfare (Prisoner's Dilemma).
        2. How repeated interaction and reciprocity sustain cooperation (Axelrod Iterated Tournament).
        3. Why predictable actions are exploited in zero-sum conflicts and how mixed strategies restore balance (Matching Pennies).
        4. How to systematically solve for pure and mixed Nash equilibria with dynamic algorithmic solvers (Payoff Matrix Analyzer).
        5. How institutional rules can be engineered to guarantee fair division and uncover positive-sum preference dividends (Cake-Cutting & Mechanism Design).
        """
    )

    col_ab1, col_ab2 = st.columns(2)
    with col_ab1:
        render_html(
            """
            <div class="strategia-card">
                <h4 style="color: #38bdf8;">Technical Architecture</h4>
                <ul style="font-size: 0.9rem; color: #cbd5e1; line-height: 1.7;">
                    <li><b>Framework</b>: Streamlit 1.60 + Python 3.14</li>
                    <li><b>Solver Engine</b>: Pure mathematical solvers for best responses, strict/weak dominance, pure & mixed Nash equilibria</li>
                    <li><b>Visualizations</b>: Plotly 7.1 dark-themed interactive surfaces, trajectories, and cake partitions</li>
                    <li><b>UI System</b>: Custom CSS SaaS dashboard architecture with responsive components</li>
                    <li><b>Modularity</b>: Decoupled <code>core/</code> calculation engines and <code>ui/</code> visual layers</li>
                </ul>
            </div>
            """
        )

    with col_ab2:
        render_html(
            """
            <div class="strategia-card">
                <h4 style="color: #34d399;">Theoretical Bibliography</h4>
                <ul style="font-size: 0.9rem; color: #cbd5e1; line-height: 1.7;">
                    <li><b>von Neumann & Morgenstern (1944)</b>: <i>Theory of Games and Economic Behavior</i></li>
                    <li><b>John Nash (1950)</b>: <i>Equilibrium Points in N-Person Games</i> (PNAS)</li>
                    <li><b>Robert Axelrod (1984)</b>: <i>The Evolution of Cooperation</i></li>
                    <li><b>Brams & Taylor (1996)</b>: <i>Fair Division: From Cake-Cutting to Dispute Resolution</i></li>
                    <li><b>Hurwicz, Maskin, Myerson (2007)</b>: <i>Foundations of Mechanism Design</i> (Nobel Memorial Prize)</li>
                </ul>
            </div>
            """
        )
