"""
Custom Theme, Dark Mode CSS, and UI Component Helpers for Strategia.
Provides a modern SaaS-style educational dashboard aesthetic.
"""

import textwrap
import streamlit as st


def render_html(html_str: str):
    """Render pure HTML safely without Markdown parser treating indented text as code blocks."""
    cleaned = textwrap.dedent(html_str).strip()
    if hasattr(st, "html"):
        st.html(cleaned)
    else:
        st.markdown(cleaned, unsafe_allow_html=True)


def apply_custom_theme():
    """Inject polished dark-mode SaaS dashboard CSS into the Streamlit app."""
    custom_css = """
    <style>
        /* Base typography & dark palette */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

        :root {
            --bg-primary: #0a0e17;
            --bg-secondary: #111827;
            --bg-card: #161f30;
            --bg-card-hover: #1c283f;
            --border-color: #243247;
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --text-muted: #6b7280;
            --accent-emerald: #10b981;
            --accent-cyan: #06b6d4;
            --accent-indigo: #6366f1;
            --accent-amber: #f59e0b;
            --accent-rose: #f43f5e;
            --glow-cyan: rgba(6, 182, 212, 0.15);
            --glow-emerald: rgba(16, 185, 129, 0.15);
        }

        /* Streamlit main background */
        .stApp {
            background-color: var(--bg-primary);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--text-primary);
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #0d121f !important;
            border-right: 1px solid var(--border-color);
        }
        
        section[data-testid="stSidebar"] .stRadio label {
            color: var(--text-primary) !important;
            font-size: 0.95rem;
            padding: 4px 0;
        }

        /* Header typography */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Inter', sans-serif !important;
            font-weight: 700 !important;
            color: #ffffff !important;
            letter-spacing: -0.02em;
        }

        /* Card Container */
        .strategia-card {
            background-color: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
            transition: all 0.2s ease-in-out;
        }
        .strategia-card:hover {
            border-color: #3b82f6;
            background-color: var(--bg-card-hover);
        }

        /* Hero Banner */
        .hero-banner {
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.95) 100%);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 2rem 2.5rem;
            margin-bottom: 2rem;
            position: relative;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        }
        .hero-banner::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; height: 3px;
            background: linear-gradient(90deg, #06b6d4, #6366f1, #10b981);
        }

        /* Metric Pill */
        .metric-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            color: #e2e8f0;
        }

        /* Badges */
        .badge-cyan {
            background-color: rgba(6, 182, 212, 0.15);
            color: #38bdf8;
            border: 1px solid rgba(6, 182, 212, 0.3);
            border-radius: 6px;
            padding: 2px 8px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        .badge-emerald {
            background-color: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 6px;
            padding: 2px 8px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        .badge-amber {
            background-color: rgba(245, 158, 11, 0.15);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.3);
            border-radius: 6px;
            padding: 2px 8px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        .badge-rose {
            background-color: rgba(244, 63, 94, 0.15);
            color: #fb7185;
            border: 1px solid rgba(244, 63, 94, 0.3);
            border-radius: 6px;
            padding: 2px 8px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        .badge-indigo {
            background-color: rgba(99, 102, 241, 0.15);
            color: #818cf8;
            border: 1px solid rgba(99, 102, 241, 0.3);
            border-radius: 6px;
            padding: 2px 8px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        /* KPI Card */
        .kpi-card {
            background: linear-gradient(145deg, #162032 0%, #111827 100%);
            border: 1px solid #1f2d42;
            border-radius: 12px;
            padding: 1.2rem;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        .kpi-card .kpi-label {
            font-size: 0.8rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.3rem;
            font-weight: 600;
        }
        .kpi-card .kpi-value {
            font-size: 1.85rem;
            font-weight: 800;
            color: #ffffff;
            font-family: 'JetBrains Mono', monospace;
        }
        .kpi-card .kpi-sub {
            font-size: 0.75rem;
            color: #64748b;
            margin-top: 0.2rem;
        }

        /* Payoff Matrix Table Styling */
        .matrix-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 6px;
            margin: 1rem 0;
            font-family: 'JetBrains Mono', monospace;
        }
        .matrix-header {
            background: #1e293b;
            color: #94a3b8;
            font-weight: 600;
            padding: 10px 14px;
            border-radius: 6px;
            text-align: center;
            font-size: 0.85rem;
            border: 1px solid #334155;
        }
        .matrix-cell {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 8px;
            padding: 14px 12px;
            text-align: center;
            transition: all 0.2s;
        }
        .matrix-cell:hover {
            border-color: #38bdf8;
            background: #172033;
        }
        .matrix-cell.highlight-nash {
            background: rgba(16, 185, 129, 0.12) !important;
            border: 2px solid #10b981 !important;
            box-shadow: 0 0 15px rgba(16, 185, 129, 0.25);
        }
        .matrix-cell.highlight-selected {
            background: rgba(6, 182, 212, 0.15) !important;
            border: 2px solid #06b6d4 !important;
            box-shadow: 0 0 15px rgba(6, 182, 212, 0.25);
        }
        .cell-p1 {
            color: #38bdf8;
            font-weight: 700;
            font-size: 1.15rem;
        }
        .cell-p2 {
            color: #a78bfa;
            font-weight: 700;
            font-size: 1.15rem;
        }
        .br-marker {
            display: inline-block;
            background: rgba(16, 185, 129, 0.2);
            color: #34d399;
            font-size: 0.65rem;
            padding: 1px 4px;
            border-radius: 3px;
            margin-left: 2px;
            vertical-align: super;
        }

        /* Streamlit Button Styling */
        div.stButton > button {
            background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%) !important;
            color: white !important;
            font-weight: 600 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 0.5rem 1.25rem !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3) !important;
        }
        div.stButton > button:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 6px 18px rgba(2, 132, 199, 0.45) !important;
        }

        /* Streamlit radio and inputs in dark theme */
        div[data-baseweb="radio"] label {
            color: #e2e8f0 !important;
        }
        .stSelectbox label, .stSlider label, .stTextInput label, .stNumberInput label {
            color: #cbd5e1 !important;
            font-weight: 500 !important;
        }

        /* Code and formulas */
        code {
            font-family: 'JetBrains Mono', monospace !important;
            background-color: rgba(255, 255, 255, 0.07) !important;
            padding: 2px 6px !important;
            border-radius: 4px !important;
            color: #38bdf8 !important;
        }

        /* Expander headers */
        .streamlit-expanderHeader {
            background-color: var(--bg-card) !important;
            border-radius: 8px !important;
            color: #f1f5f9 !important;
            font-weight: 600 !important;
        }
    </style>
    """
    render_html(custom_css)


def render_hero(title: str, subtitle: str, badge: str = "Training Platform"):
    """Render a modern SaaS hero banner."""
    html = f"""<div class="hero-banner">
<div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.75rem;">
<span class="badge-cyan">{badge}</span>
<span class="metric-pill">🚀 Interactive Simulation Engine</span>
</div>
<h1 style="font-size: 2.2rem; margin: 0 0 0.5rem 0; background: linear-gradient(90deg, #ffffff, #cbd5e1); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{title}</h1>
<p style="font-size: 1.05rem; color: #94a3b8; max-width: 850px; line-height: 1.6; margin: 0;">{subtitle}</p>
</div>"""
    render_html(html)


def render_kpi(label: str, value: str, subtext: str = "", badge: str = ""):
    """Render a styled KPI metric card."""
    badge_html = f'<div style="margin-bottom: 4px;"><span class="badge-indigo">{badge}</span></div>' if badge else ""
    html = f"""<div class="kpi-card">
{badge_html}
<div class="kpi-label">{label}</div>
<div class="kpi-value">{value}</div>
<div class="kpi-sub">{subtext}</div>
</div>"""
    render_html(html)


def render_feature_card(title: str, description: str, icon: str, badge: str, badge_color: str = "cyan"):
    """Render an interactive-looking module summary card."""
    html = f"""<div class="strategia-card">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
<div style="font-size: 1.75rem;">{icon}</div>
<span class="badge-{badge_color}">{badge}</span>
</div>
<div style="font-size: 1.15rem; font-weight: 700; color: #ffffff; margin-bottom: 0.4rem;">{title}</div>
<div style="font-size: 0.88rem; color: #94a3b8; line-height: 1.5;">{description}</div>
</div>"""
    render_html(html)
