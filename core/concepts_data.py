"""
Comprehensive Game Theory & Mechanism Design Concepts Curriculum.
Structured educational definitions, mathematical representations,
practical examples, and real-world applications for all required topics.
"""

from typing import List, Dict, Any

CONCEPTS_LIST: List[Dict[str, Any]] = [
    {
        "id": "fundamentals",
        "title": "Game Theory Fundamentals",
        "category": "Foundations",
        "badge": "Core Theory",
        "icon": "📐",
        "summary": "The mathematical study of strategic interaction among rational decision-makers whose outcomes depend mutually on each other's actions.",
        "simple_explanation": (
            "Game Theory is the science of interactive strategy. Unlike standard decision theory—where a decision-maker "
            "faces a neutral environment (like predicting the weather)—in Game Theory, your optimal move depends strictly on "
            "what other intelligent participants choose, and their choices depend on yours. Every participant is assumed to "
            "act purposefully to maximize their subjective utility."
        ),
        "practical_example": (
            "Two coffee shops on opposite corners of a busy street decide whether to offer morning discounts. "
            "Neither shop can set prices in a vacuum: if Shop A slashes prices while Shop B keeps prices high, "
            "Shop A captures all commuter foot-traffic. If both slash prices, both earn lower profits than before."
        ),
        "math_representation": (
            r"""A strategic-form game $\Gamma$ is formally defined as a tuple:
$$\Gamma = \left( N, (S_i)_{i \in N}, (u_i)_{i \in N} \right)$$
Where:
- $N = \{1, 2, \dots, n\}$ is the finite set of players.
- $S_i$ is the strategy set available to player $i$. The joint strategy space is $S = S_1 \times S_2 \times \dots \times S_n$.
- $u_i : S \to \mathbb{R}$ is the utility (payoff) function mapping every joint action profile $s = (s_1, \dots, s_n)$ to player $i$'s payoff."""
        ),
        "real_world_application": (
            "Cybersecurity defense against threat actors, military deterrent strategy, 5G spectrum frequency auctions, "
            "algorithmic pricing bots on e-commerce marketplaces, and international trade negotiations."
        ),
    },
    {
        "id": "players_strategies_payoffs",
        "title": "Players, Strategies, and Payoffs",
        "category": "Foundations",
        "badge": "Anatomy",
        "icon": "♟️",
        "summary": "The three constitutional pillars of any game: who acts, what they can choose, and what outcomes they value.",
        "simple_explanation": (
            "Every game requires three essential components:\n"
            "1. **Players**: Autonomous agents who make choices (individuals, firms, algorithms, nations).\n"
            "2. **Strategies**: Complete contingent plans of action specifying what a player will do in every possible situation.\n"
            "3. **Payoffs**: Numerical utility values reflecting how much each player prefers each possible resulting outcome."
        ),
        "practical_example": (
            "In commercial aviation, Boeing and Airbus are the **Players**. Deciding whether to invest billions in a "
            "new hydrogen aircraft or iterate on existing airframes are the **Strategies**. The resulting net market share "
            "and discounted operating profits over 20 years are the **Payoffs**."
        ),
        "math_representation": (
            r"""For a profile of choices $s = (s_i, s_{-i}) \in S$, where $s_i \in S_i$ is player $i$'s choice and $s_{-i} \in S_{-i}$ denotes all opponents' choices:
$$u_i(s) = u_i(s_i, s_{-i}) \in \mathbb{R}$$
Preferences obey the von Neumann-Morgenstern axioms of expected utility:
$$s \succsim_i s' \iff u_i(s) \ge u_i(s')$$"""
        ),
        "real_world_application": (
            "Drafting business partnership contracts, bidding on procurement tenders, and architecting ride-hailing pricing systems."
        ),
    },
    {
        "id": "payoff_matrix",
        "title": "Payoff Matrices & Normal Form",
        "category": "Foundations",
        "badge": "Representation",
        "icon": "📊",
        "summary": "A tabular visual representation of a simultaneous-move game mapping every strategy profile to player utilities.",
        "simple_explanation": (
            "A payoff matrix organizes a simultaneous two-player game into a grid. Rows represent Player 1's choices, "
            "columns represent Player 2's choices, and each cell displays a pair of numbers $(u_1, u_2)$: the first number "
            "is the row player's reward and the second number is the column player's reward."
        ),
        "practical_example": (
            "A $2 \times 2$ grid showing whether two tech companies should launch a new AI feature on Monday or Friday. "
            "Looking at the four cells reveals the competitive outcome under every timing scenario."
        ),
        "math_representation": (
            r"""For a $2 \times 2$ game where $S_1 = \{A_1, A_2\}$ and $S_2 = \{B_1, B_2\}$:
$$M = \begin{pmatrix} (u_1(A_1, B_1), u_2(A_1, B_1)) & (u_1(A_1, B_2), u_2(A_1, B_2)) \\ (u_1(A_2, B_1), u_2(A_2, B_1)) & (u_1(A_2, B_2), u_2(A_2, B_2)) \end{pmatrix}$$
Row index $i \in \{1, 2\}$, Column index $j \in \{1, 2\}$."""
        ),
        "real_world_application": (
            "Executive war-gaming, corporate litigation settlement analysis, and OPEC oil production quota agreements."
        ),
    },
    {
        "id": "dominant_strategies",
        "title": "Dominant Strategies (Strict vs Weak)",
        "category": "Solution Concepts",
        "badge": "Strategic Rationality",
        "icon": "👑",
        "summary": "A strategy that yields a strictly or weakly superior payoff compared to all alternatives, regardless of what opponents do.",
        "simple_explanation": (
            "A strategy is **strictly dominant** if it is your best move no matter what the other player does. "
            "When you have a dominant strategy, you don't even need to guess or predict your opponent's move—you should "
            "play your dominant strategy every single time. Conversely, a **strictly dominated strategy** is never an optimal choice "
            "and can be eliminated from rational consideration."
        ),
        "practical_example": (
            "Using a seatbelt in a car: regardless of whether other drivers drive safely or erratically, buckling up "
            "strictly improves your personal safety payoff in all scenarios."
        ),
        "math_representation": (
            r"""A strategy $s_i^* \in S_i$ is **strictly dominant** for player $i$ if:
$$\forall s_i' \in S_i \setminus \{s_i^*\}, \quad \forall s_{-i} \in S_{-i}: \quad u_i(s_i^*, s_{-i}) > u_i(s_i', s_{-i})$$
It is **weakly dominant** if:
$$\forall s_i' \in S_i, \quad \forall s_{-i} \in S_{-i}: \quad u_i(s_i^*, s_{-i}) \ge u_i(s_i', s_{-i})$$
with strict inequality for at least one opponent profile $s_{-i}$."""
        ),
        "real_world_application": (
            "Vickrey second-price auctions: bidding your true valuation is a weakly dominant strategy, eliminating any incentive to speculate."
        ),
    },
    {
        "id": "best_responses",
        "title": "Best Responses",
        "category": "Solution Concepts",
        "badge": "Optimization",
        "icon": "🎯",
        "summary": "The strategy that maximizes a player's payoff holding the specific choices of other players fixed.",
        "simple_explanation": (
            "A best response answers the question: *'Given that my opponent just chose strategy X, what single move gives me "
            "the highest possible payoff?'* A player evaluates their alternatives along that specific column or row, picking "
            "the highest number."
        ),
        "practical_example": (
            "If your competitor announces they will host their annual tech conference in Las Vegas in November, your company's "
            "best response might be to host yours in San Francisco in October to avoid direct cannibalization."
        ),
        "math_representation": (
            r"""The best-response correspondence for player $i$ given opponents' profile $s_{-i}$ is:
$$BR_i(s_{-i}) = \arg\max_{s_i \in S_i} u_i(s_i, s_{-i}) = \{ s_i \in S_i \mid \forall s_i' \in S_i, \, u_i(s_i, s_{-i}) \ge u_i(s_i', s_{-i}) \}$$"""
        ),
        "real_world_application": (
            "Dynamic automated repricing algorithms on Amazon, and search engine ad bidding in real-time auctions."
        ),
    },
    {
        "id": "nash_equilibrium",
        "title": "Nash Equilibrium",
        "category": "Solution Concepts",
        "badge": "Core Equilibrium",
        "icon": "⚖️",
        "summary": "A state of mutual stability where no player can unilaterally improve their payoff by deviating from their chosen strategy.",
        "simple_explanation": (
            "Introduced by Nobel laureate John Nash in 1950, a Nash equilibrium is a self-enforcing agreement. "
            "Once all players reach this state, no individual player has any regret or incentive to change their move alone. "
            "It is a point of mutual best responses: everyone is doing the best they can, given what everyone else is doing."
        ),
        "practical_example": (
            "Driving on the right side of the road in the United States. If everyone drives on the right, no single driver "
            "can benefit by switching to the left side alone; doing so would cause a catastrophic head-on collision."
        ),
        "math_representation": (
            r"""A strategy profile $s^* = (s_1^*, \dots, s_n^*) \in S$ is a **Nash Equilibrium** if and only if:
$$\forall i \in N, \quad \forall s_i \in S_i: \quad u_i(s_i^*, s_{-i}^*) \ge u_i(s_i, s_{-i}^*)$$
Equivalently, every player's action is a best response to the profile:
$$s_i^* \in BR_i(s_{-i}^*) \quad \forall i \in N$$"""
        ),
        "real_world_application": (
            "Network routing protocols (Internet traffic routing at equilibrium), telecommunications standard setting, and nuclear arms deterrence."
        ),
    },
    {
        "id": "zero_sum",
        "title": "Zero-Sum Games & Minimax",
        "category": "Game Types",
        "badge": "Pure Conflict",
        "icon": "⚔️",
        "summary": "Games of pure competition where the total wealth is fixed: one player's gain is exactly equal to the other's loss.",
        "simple_explanation": (
            "In a zero-sum game, there is no possibility of mutual cooperation or mutual ruin; the pie cannot grow or shrink. "
            "For every dollar or point Player 1 wins, Player 2 loses exactly one dollar or point. Under John von Neumann's "
            "celebrated Minimax Theorem, optimal play involves minimizing your maximum possible loss."
        ),
        "practical_example": (
            "Poker, Chess, penalty kicks in soccer (goalkeeper vs striker), or high-frequency stock arbitrage where one trader's "
            "profit matches another trader's slippage loss."
        ),
        "math_representation": (
            r"""For all strategy profiles $s \in S$:
$$u_1(s) + u_2(s) = 0 \iff u_1(s) = -u_2(s)$$
By von Neumann's Minimax Theorem, the game value $V$ satisfies:
$$V = \max_{p \in \Delta(S_1)} \min_{q \in \Delta(S_2)} E[u_1(p, q)] = \min_{q \in \Delta(S_2)} \max_{p \in \Delta(S_1)} E[u_1(p, q)]$$"""
        ),
        "real_world_application": (
            "Cybersecurity intrusion detection, military missile interception, and financial derivatives hedging."
        ),
    },
    {
        "id": "non_zero_sum",
        "title": "Non-Zero-Sum Games & Pareto Efficiency",
        "category": "Game Types",
        "badge": "Cooperation & Conflict",
        "icon": "🤝",
        "summary": "Interactions where players can jointly create value (win-win) or destroy value (lose-lose), separating equilibrium from efficiency.",
        "simple_explanation": (
            "Most human, business, and political interactions are non-zero-sum. Both parties can gain through cooperation "
            "or trade, or both can suffer devastating losses from conflict. Crucially, a Nash equilibrium is NOT guaranteed to "
            "be Pareto efficient: individual rationality can produce collective disaster."
        ),
        "practical_example": (
            "International trade tariffs. When two nations engage in open trade, both expand consumer surplus. "
            "When both impose retaliatory trade tariffs, both domestic economies suffer inflation and deadweight loss."
        ),
        "math_representation": (
            r"""The sum of payoffs varies across states: $\sum_{i \in N} u_i(s) \ne \text{constant}$.
An outcome $s$ is **Pareto Efficient** if there is no other outcome $s' \in S$ such that:
$$\forall i \in N, \, u_i(s') \ge u_i(s) \quad \text{and} \quad \exists j \in N, \, u_j(s') > u_j(s)$$"""
        ),
        "real_world_application": (
            "Supply chain buyer-supplier contracts, joint scientific research collaborations, and climate change accords."
        ),
    },
    {
        "id": "mixed_strategies",
        "title": "Mixed Strategies & Randomization",
        "category": "Solution Concepts",
        "badge": "Probabilistic Play",
        "icon": "🎲",
        "summary": "Playing a probability distribution over available pure actions to keep opponents guessing and neutralize exploitation.",
        "simple_explanation": (
            "When a game has no pure-strategy Nash equilibrium (like Rock-Paper-Scissors or Matching Pennies), playing any "
            "single predictable move makes you vulnerable to being exploited. Instead, rational players randomize their moves. "
            "In equilibrium, your chosen probability distribution makes your opponent completely indifferent between their options."
        ),
        "practical_example": (
            "A tennis player serving to an opponent: if the server always serves to the opponent's backhand, the receiver will "
            "anticipate it and step around. The server must randomize between serving wide and serving down the T."
        ),
        "math_representation": (
            r"""A mixed strategy $\sigma_i \in \Delta(S_i)$ assigns probabilities $\sigma_i(s_i)$ such that:
$$\sum_{s_i \in S_i} \sigma_i(s_i) = 1, \quad \sigma_i(s_i) \ge 0$$
Nash's Existence Theorem (1950): Every finite game has at least one Nash equilibrium in pure or mixed strategies."""
        ),
        "real_world_application": (
            "Randomized security patrols at airports, tax audit algorithms by revenue agencies, and soccer penalty kick strategies."
        ),
    },
    {
        "id": "expected_payoff",
        "title": "Expected Payoff",
        "category": "Foundations",
        "badge": "Probability",
        "icon": "📈",
        "summary": "The probability-weighted average of payoffs across all possible outcomes under mixed strategies.",
        "simple_explanation": (
            "When players randomize, the exact outcome is uncertain. The expected payoff calculates the long-run average "
            "return you would earn if the game were played thousands of times under those probability distributions."
        ),
        "practical_example": (
            "A venture capital fund investing in 10 early-stage startups: while 7 may fail and return zero, 2 return $3\times$, "
            "and 1 returns $50\times$, the expected portfolio return is positive and mathematically calculated."
        ),
        "math_representation": (
            r"""For independent mixed strategies $\sigma_1 \in \Delta(S_1)$ and $\sigma_2 \in \Delta(S_2)$:
$$E[u_i(\sigma_1, \sigma_2)] = \sum_{s_1 \in S_1} \sum_{s_2 \in S_2} \sigma_1(s_1) \sigma_2(s_2) u_i(s_1, s_2)$$"""
        ),
        "real_world_application": (
            "Insurance underwriting risk calculation, algorithmic high-frequency trading, and portfolio asset allocation."
        ),
    },
    {
        "id": "prisoners_dilemma",
        "title": "Prisoner's Dilemma & Social Dilemmas",
        "category": "Canonical Games",
        "badge": "The Core Paradox",
        "icon": "⛓️",
        "summary": "The archetypal paradox showing how individual rationality causes mutual defection, destroying social surplus.",
        "simple_explanation": (
            "Two suspects are questioned in separate cells. For both suspects, confessing (defecting) strictly dominates remaining "
            "silent, regardless of what the accomplice does. Consequently, both rationally confess, receiving a harsh sentence "
            "(1, 1). Yet if both had cooperated and remained silent, both would have received a light sentence (3, 3)!"
        ),
        "practical_example": (
            "Advertising competition: Pepsi and Coca-Cola both spend billions on Super Bowl ads. If neither advertised, they would "
            "split the beverage market and pocket billions in ad savings. But if one stops, the other gains market dominance."
        ),
        "math_representation": (
            r"""Payoffs obey the canonical ordering: Temptation $T >$ Reward $R >$ Punishment $P >$ Sucker $S$:
$$T > R > P > S \quad \text{and} \quad 2R > T + S$$
In our normalized simulator: $T=5, R=3, P=1, S=0$.
The unique Nash Equilibrium is $(Defect, Defect)$ with payoff $(P, P)$, which is Pareto-dominated by $(Cooperate, Cooperate)$ with payoff $(R, R)$."""
        ),
        "real_world_application": (
            "Overfishing in international waters (Tragedy of the Commons), global greenhouse gas emissions reductions, and corporate price wars."
        ),
    },
    {
        "id": "matching_pennies",
        "title": "Matching Pennies",
        "category": "Canonical Games",
        "badge": "Pure Asymmetry",
        "icon": "🪙",
        "summary": "A fundamental zero-sum game demonstrating the necessity of mixed-strategy equilibria.",
        "simple_explanation": (
            "Two players simultaneously reveal a coin showing Heads or Tails. Player 1 wins if coins match; Player 2 wins if "
            "coins differ. If Player 1 plays Heads predictably, Player 2 responds with Tails. If Player 2 plays Tails predictably, "
            "Player 1 switches to Tails to match. The only stable state is completely randomized 50/50 play."
        ),
        "practical_example": (
            "A baseball pitcher deciding between a Fastball and a Changeup vs a batter anticipating the pitch velocity. "
            "If the pitcher's pattern is discovered, the batter hits a home run."
        ),
        "math_representation": (
            r"""Payoff matrix:
$$M = \begin{pmatrix} (1, -1) & (-1, 1) \\ (-1, 1) & (1, -1) \end{pmatrix}$$
No pure Nash equilibrium exists. The unique mixed Nash equilibrium is:
$$p^* = P(\text{Heads}_1) = \frac{1}{2}, \quad q^* = P(\text{Heads}_2) = \frac{1}{2}$$
Expected payoffs: $E[u_1] = 0, \quad E[u_2] = 0$."""
        ),
        "real_world_application": (
            "Evasion and tracking in submarine warfare, soccer goalkeeper penalty direction, and anti-fraud fraud detection algorithms."
        ),
    },
    {
        "id": "cake_cutting",
        "title": "Cake-Cutting & Fair Division",
        "category": "Mechanism Design",
        "badge": "Resource Allocation",
        "icon": "🍰",
        "summary": "Protocols that divide divisible resources among agents to guarantee fairness criteria without centralized knowledge.",
        "simple_explanation": (
            "How do two siblings share a slice of cake without fighting? Use **'I cut, you choose'**! One person cuts the cake into "
            "two pieces, and the second person chooses their piece. Because the cutter gets whatever is left over, they have an "
            "ironclad incentive to cut the cake into two pieces of exactly equal value according to their own taste."
        ),
        "practical_example": (
            "Dividing business assets in a corporate dissolution, dissolving joint ventures, or settling estate inheritances among heirs."
        ),
        "math_representation": (
            r"""Let $X = [0, 1]$ be the cake. Each agent $i$ has a non-negative continuous measure $\mu_i$ where $\mu_i(X) = 1$.
Key properties of partition $A = (A_1, A_2)$:
1. **Proportionality**: $\mu_i(A_i) \ge \frac{1}{n} = \frac{1}{2}$ for all $i$.
2. **Envy-Freeness**: $\mu_i(A_i) \ge \mu_i(A_j)$ for all $i, j$.
For $n=2$, cut-and-choose guarantees both proportionality and envy-freeness!"""
        ),
        "real_world_application": (
            "The United Nations Convention on the Law of the Sea (seabed mining partition rule), international boundary arbitration, and divorce mediation."
        ),
    },
    {
        "id": "mechanism_design",
        "title": "Mechanism Design & Reverse Game Theory",
        "category": "Mechanism Design",
        "badge": "Institutional Engineering",
        "icon": "⚙️",
        "summary": "Engineering rules and incentives so that self-interested participants naturally achieve a socially desirable objective.",
        "simple_explanation": (
            "If Game Theory asks: *'Given the rules of this game, how will players act?'*, Mechanism Design asks the reverse: "
            "*'Given that players will act in their own selfish interest, what rules should we design so that the equilibrium outcome "
            "is fair, efficient, or revenue-maximizing?'* Often referred to as 'reverse game theory'."
        ),
        "practical_example": (
            "The Federal Communications Commission (FCC) spectrum auctions designed by Paul Milgrom and Robert Wilson, which raised "
            "over $100 billion for public taxpayers while efficiently allocating cellular bands to the most productive wireless carriers."
        ),
        "math_representation": (
            r"""A mechanism $\mathcal{M} = (S_1, \dots, S_n, g)$ defines strategy spaces and an outcome rule $g : S \to X$.
A mechanism is **Incentive Compatible (Strategy-Proof)** if truth-telling is a dominant strategy:
$$\forall i, \quad u_i(g(\theta_i, \theta_{-i}), \theta_i) \ge u_i(g(\hat{\theta}_i, \theta_{-i}), \theta_i) \quad \forall \hat{\theta}_i$$
By the **Revelation Principle**, any social choice function implementable in any equilibrium can be implemented truthfully in a direct mechanism."""
        ),
        "real_world_application": (
            "National Resident Matching Program (medical residency matching), Google and Meta ad auction exchanges, kidney exchange donor matching algorithms."
        ),
    },
    {
        "id": "incentives_strategic",
        "title": "Incentives and Strategic Decision-Making",
        "category": "Mechanism Design",
        "badge": "Behavioral Alignment",
        "icon": "💡",
        "summary": "Aligning private motivations with systemic goals to prevent moral hazard, adverse selection, and free-riding.",
        "simple_explanation": (
            "People respond to incentives. When rules fail to anticipate rational self-interest, systems suffer from perverse consequences "
            "(the 'Cobra Effect'). Good mechanism design ensures that participants do well for themselves *by* doing what is best for the system."
        ),
        "practical_example": (
            "Carbon tax with dividend rebates: taxing carbon emissions creates an immediate financial incentive for factories to innovate "
            "green technologies, aligning private profit motives with global emissions reduction."
        ),
        "math_representation": (
            r"""An agent chooses effort $e$ to maximize private surplus:
$$\max_e \; E[w(y(e))] - c(e)$$
Where $w(y)$ is the compensation schedule, $y(e) = e + \epsilon$ is observable output with noise $\epsilon$, and $c(e)$ is private effort cost.
Optimal design satisfies the **Participation Constraint (Individual Rationality)**:
$$E[u(w, e)] \ge \bar{u}$$
and the **Incentive Compatibility Constraint**."""
        ),
        "real_world_application": (
            "Executive stock compensation vesting schedules, congestion road pricing in London and Singapore, and peer-to-peer insurance risk pooling."
        ),
    },
]

# Interactive Quiz Questions for self-assessment
QUIZ_QUESTIONS = [
    {
        "question": "In the standard Prisoner's Dilemma, what is the unique pure-strategy Nash equilibrium?",
        "options": [
            "(Confess, Confess) / (Defect, Defect)",
            "(Remain Silent, Remain Silent) / (Cooperate, Cooperate)",
            "There is no pure Nash equilibrium",
            "(Remain Silent, Confess)",
        ],
        "correct": 0,
        "explanation": "Confessing (defecting) strictly dominates remaining silent for both players. Therefore, (Confess, Confess) is the unique Nash equilibrium, even though mutual cooperation would yield higher utility.",
    },
    {
        "question": "Why does the Matching Pennies game lack a pure-strategy Nash equilibrium?",
        "options": [
            "Because one player wants to match while the other wants to mismatch, causing cyclical best responses",
            "Because both players always prefer Tails",
            "Because the payoffs sum to a positive number",
            "Because Player 1 has a strictly dominant strategy",
        ],
        "correct": 0,
        "explanation": "Matching Pennies is a zero-sum game of pure conflict. In every pure outcome, the losing player can strictly improve by flipping their choice, so no pure profile is mutually stable.",
    },
    {
        "question": "What is the optimal cut position for the Cutter in a homogeneous Cut-and-Choose cake division?",
        "options": [
            "Exactly 50% / equal division",
            "75% to try to secure the larger piece",
            "25% to confuse the chooser",
            "Any cut position gives the same result",
        ],
        "correct": 0,
        "explanation": "Because the Chooser selects first and will take the larger piece, cutting anything other than 50% guarantees the Cutter ends up with the smaller piece (<50%). Maximin strategy requires an exact 50/50 cut.",
    },
    {
        "question": "What does it mean for an allocation to be 'Envy-Free'?",
        "options": [
            "No agent values another agent's assigned portion strictly more than their own assigned portion",
            "Both agents receive mathematically identical physical slices",
            "All agents receive an equal dollar amount",
            "The sum of utilities is maximized",
        ],
        "correct": 0,
        "explanation": "Envy-freeness means that according to each player's own subjective valuation, their own allocated piece is at least as valuable as any other player's piece.",
    },
    {
        "question": "Under what condition can cooperation emerge in the Prisoner's Dilemma?",
        "options": [
            "When the game is repeated indefinitely with a sufficiently high discount factor (future matters)",
            "When players are limited to playing only once",
            "When the temptation payoff is doubled",
            "Never, cooperation is mathematically impossible in game theory",
        ],
        "correct": 0,
        "explanation": "According to the Folk Theorem, in infinitely repeated or indefinite games, the threat of future punishment (such as Tit-for-Tat or Grim Trigger) makes mutual cooperation sustainable as a subgame perfect equilibrium.",
    },
    {
        "question": "What core property makes a second-price sealed-bid (Vickrey) auction strategy-proof?",
        "options": [
            "Bidding your true valuation is a weakly dominant strategy, regardless of other bids",
            "The winner pays the highest bid",
            "Bidders know each other's valuations in advance",
            "The seller guarantees a minimum reserve price",
        ],
        "correct": 0,
        "explanation": "Because the winner pays the second-highest bid, overbidding risks paying more than your valuation, and underbidding risks losing a profitable item. Truthful bidding is a weakly dominant strategy.",
    },
]
