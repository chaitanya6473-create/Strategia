# Strategia: An Interactive Web-Based Learning Platform for Game Theory and Mechanism Design

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.60-FF4B4B.svg)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-7.1-3F4F75.svg)](https://plotly.com/)
[![Tests](https://img.shields.io/badge/Tests-12%20Passed-10B981.svg)]()

**Strategia** is a modern, interactive educational platform designed to help students, researchers, and practitioners explore and experiment with foundational concepts from **Game Theory and Mechanism Design** through live simulations, visual proofs, and interactive experiments.

Developed as a capstone demonstration for a four-week Game Theory and Mechanism Design training program, Strategia bridges the gap between abstract mathematical formulas and strategic intuition.

---

## 🌟 Key Highlights & Features

### 1. ⚔️ Module 1: Prisoner's Dilemma
- **Single-Shot Dilemma**: Interactive suspect choices (`Remain Silent` vs `Confess`), real-time utility calculations, dominant strategy mathematical proof, and visual demonstration of Pareto suboptimality ($3,3 > 1,1$).
- **Iterated Tournament (IPD)**: Simulate repeated games between 8 classic strategies:
  - *Tit-for-Tat* (Reciprocal, nice, forgiving)
  - *Always Cooperate* (The Saint)
  - *Always Defect* (The Cheater)
  - *Grim Trigger* (Unforgiving retaliation)
  - *Pavlov* (Win-Stay, Lose-Shift)
  - *Tit-for-Two-Tats* (Extra forgiving)
  - *Suspicious Tit-for-Tat*
  - *Random Agent*
- **Noise / Trembling Hand**: Configurable execution noise to simulate real-world misunderstandings.
- **Axelrod Round-Robin Arena**: Execute full pairwise tournaments with automated leaderboards and analysis of Axelrod's four cooperation rules.

### 2. 🪙 Module 2: Matching Pennies & Zero-Sum Conflict
- **Interactive Human vs. AI Game**: Play live as the Matcher or Mismatcher against three AI intelligence tiers:
  - *Pattern-Tracking AI*: Tracks your choices and exploits predictable frequencies.
  - *Minimax Equilibrium AI*: Pure 50/50 randomized defense.
  - *Biased Predictable AI*: Demonstrates how bias is exploited.
- **Mixed Strategy Explorer**: Interactive sliders for $p$ and $q$, dynamic 2D response lines, and a **3D interactive Plotly saddle surface** illustrating John von Neumann's Minimax Theorem at the saddle point $(0.5, 0.5, 0)$.
- **Monte Carlo Convergence**: Simulate hundreds of rounds showing the Law of Large Numbers converging to zero-sum balance.

### 3. 🧮 Module 3: Payoff Matrix Analyzer
- **Custom 2×2 Game Designer**: Enter custom player names, strategy labels, and payoff pairs $(u_1, u_2)$.
- **7 Classical Presets**: Instant loading of *Prisoner's Dilemma*, *Matching Pennies*, *Stag Hunt*, *Battle of the Sexes*, *Hawk-Dove / Chicken*, *Pure Coordination*, and *Deadlock*.
- **Algorithmic Equilibrium Solver**:
  - Mutual Best Response correspondences ($BR_1, BR_2$).
  - Strictly and weakly dominant strategy identification.
  - Pure-strategy Nash equilibrium detection with visual grid highlighting.
  - Mixed-strategy Nash equilibrium solver with algebraic indifference derivations.
  - Pareto efficiency analysis.
  - Step-by-step mathematical explanations.

### 4. 🍰 Module 4: Cake-Cutting & Fair Division
- **Homogeneous Cake (Cut-and-Choose)**: Slider-based cut division ($1\%$ to $99\%$) with visual allocation bars.
- **Greed Penalty Demonstration**: Proves why an asymmetric cut penalizes the cutter and establishes the $50/50$ cut as the unique maximin strategy.
- **Heterogeneous Preferences (Mechanism Design Surplus)**:
  - Customizable toppings/flavors (e.g. Chocolate vs Strawberry).
  - Demonstrates how diverging subjective valuations create a **positive-sum dividend** where total satisfaction exceeds $100\%$ ($V_1 + V_2 > 1.0$), envy-free!
- **Fairness Axiom Audits**: Real-time evaluation of **Proportionality**, **Envy-Freeness**, **Equitability**, and **Strategy-Proofness**.

### 5. 📚 Module 5: Game Theory Concepts Curriculum & Quiz
- **15 Curricular Topics**:
  1. Game Theory Fundamentals
  2. Players, Strategies, and Payoffs
  3. Payoff Matrices & Normal Form
  4. Dominant Strategies (Strict vs Weak)
  5. Best Responses
  6. Nash Equilibrium
  7. Zero-Sum Games & Minimax
  8. Non-Zero-Sum Games & Pareto Efficiency
  9. Mixed Strategies & Randomization
  10. Expected Payoff
  11. Prisoner's Dilemma & Social Dilemmas
  12. Matching Pennies
  13. Cake-Cutting & Fair Division
  14. Mechanism Design & Reverse Game Theory
  15. Incentives and Strategic Decision-Making
- Each topic structured with:
  1. *Simple, intuitive explanation*
  2. *Practical scenario*
  3. *Mathematical representation with KaTeX formulas*
  4. *Real-world industrial/economic application*
- **Interactive Knowledge Check**: 6-question quiz with instant feedback, scoring, and explanations.

### 6. 🏠 SaaS Dashboard & Dark Theme
- Modern SaaS aesthetic with custom CSS glassmorphism cards, glowing status badges, and responsive tables.
- Dark Plotly visualizations customized with cyan, violet, emerald, and amber palettes.

---

## 🏗️ Software Architecture

```
chaitanya-project/
├── app.py                     # Main Streamlit application and page router
├── core/
│   ├── __init__.py
│   ├── game_solver.py         # 2x2 game solver (best responses, dominance, pure & mixed Nash)
│   ├── iterated_pd.py         # Iterated Prisoner's Dilemma engine & 8 Axelrod strategies
│   ├── cake_cutting.py        # Fair division mathematics (homogeneous & heterogeneous)
│   └── concepts_data.py       # 15 structured curriculum definitions & quiz questions
├── ui/
│   ├── __init__.py
│   ├── theme.py               # Dark SaaS theme CSS, hero banner, KPI cards, badges
│   ├── charts.py              # Plotly chart generators (trajectories, 3D saddle surface, cake visualizer)
│   └── matrix_view.py         # Interactive HTML/CSS payoff matrix visualizer with BR badges
└── tests/
    └── test_strategia.py      # Automated test suite (12 pytest unit tests)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- Pip

### Installation
Clone the repository and install the dependencies:
```bash
pip install streamlit pandas plotly numpy pytest
```

### Running the Application
Launch the Streamlit web dashboard:
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501`.

---

## 🧪 Running Unit Tests

To run the automated verification suite:
```bash
python -m pytest -v
```

All 12 unit tests verify mathematical correctness:
- Strictly and weakly dominant strategies
- Pure-strategy Nash equilibria across 4 classic game topologies
- Mixed-strategy indifference calculations and saddle point stability
- Iterated Prisoner's Dilemma strategies and tournament scoring
- Cake-cutting proportionality, envy-freeness, and preference dividends
- Curriculum and quiz dataset completeness

---

## 📖 Theoretical References
- **von Neumann, J., & Morgenstern, O. (1944).** *Theory of Games and Economic Behavior*. Princeton University Press.
- **Nash, J. (1950).** *Equilibrium Points in N-Person Games*. Proceedings of the National Academy of Sciences, 36(1), 48-49.
- **Axelrod, R. (1984).** *The Evolution of Cooperation*. Basic Books.
- **Brams, S. J., & Taylor, A. D. (1996).** *Fair Division: From Cake-Cutting to Dispute Resolution*. Cambridge University Press.
- **Hurwicz, L., Maskin, E., & Myerson, R. (2007).** *Foundations of Mechanism Design*. Nobel Memorial Prize in Economic Sciences.

---

## 📄 License
This educational project is created for academic training evaluation and learning purposes.
