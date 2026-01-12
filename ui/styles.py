"""Modern, data-focused CSS for Competition Analytics Dashboard."""

MODERN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Outfit:wght@300;400;500;600;700&display=swap');

:root {
    --bg-primary: #0a0e17;
    --bg-secondary: #111827;
    --bg-tertiary: #1f2937;
    --bg-card: #151c2c;
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --accent-primary: #6366f1;
    --accent-secondary: #8b5cf6;
    --accent-cyan: #06b6d4;
    --border-color: #2d3748;
    --success: #10b981;
    --warning: #f59e0b;
    --danger: #ef4444;
    --glow-primary: rgba(99, 102, 241, 0.15);
}

/* Main app styling */
.stApp {
    background: linear-gradient(135deg, var(--bg-primary) 0%, #0d1321 50%, #0a0e17 100%);
    font-family: 'Outfit', sans-serif;
}

/* Remove default padding for cleaner look */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headers */
.stApp h1, .stApp h2, .stApp h3 {
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-primary) !important;
    font-weight: 600;
    letter-spacing: -0.02em;
}

.stApp h1 {
    font-size: 2rem;
    background: linear-gradient(135deg, #f1f5f9 0%, #94a3b8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: var(--bg-secondary);
    border-right: 1px solid var(--border-color);
}

[data-testid="stSidebar"] * {
    color: var(--text-primary) !important;
}

[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600;
}

/* Tab styling - sleek pill design */
.stTabs [data-baseweb="tab-list"] {
    background: var(--bg-secondary);
    border-radius: 16px;
    padding: 6px;
    gap: 4px;
    border: 1px solid var(--border-color);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
}

.stTabs [data-baseweb="tab"] {
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-secondary) !important;
    background: transparent;
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: 500;
    font-size: 0.9rem;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    border: none;
}

.stTabs [data-baseweb="tab"]:hover {
    background: var(--bg-tertiary);
    color: var(--text-primary) !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%) !important;
    color: white !important;
    box-shadow: 0 4px 15px var(--glow-primary);
}

.stTabs [data-baseweb="tab-panel"] {
    background: transparent;
    padding: 28px 0;
}

/* Metrics styling */
[data-testid="stMetric"] {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 24px;
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: var(--accent-primary);
    box-shadow: 0 0 20px var(--glow-primary);
}

[data-testid="stMetric"] label {
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-muted) !important;
    font-size: 0.75rem !important;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

[data-testid="stMetric"] [data-testid="stMetricValue"] {
    font-family: 'JetBrains Mono', monospace !important;
    color: var(--text-primary) !important;
    font-size: 1.75rem !important;
    font-weight: 600;
}

[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    font-family: 'JetBrains Mono', monospace !important;
}

/* DataFrames */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border-color);
    border-radius: 16px;
    overflow: hidden;
    background: var(--bg-card);
}

/* Buttons */
.stButton > button {
    font-family: 'Outfit', sans-serif !important;
    background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
    color: white !important;
    border: none;
    border-radius: 12px;
    font-weight: 500;
    padding: 0.6rem 1.25rem;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 4px 15px var(--glow-primary);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px var(--glow-primary);
}

.stButton > button:active {
    transform: translateY(0);
}

/* Select boxes */
.stSelectbox > div > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 12px !important;
    transition: border-color 0.2s ease;
}

.stSelectbox > div > div:hover {
    border-color: var(--accent-primary) !important;
}

.stSelectbox > div > div > div {
    color: var(--text-primary) !important;
    font-family: 'Outfit', sans-serif !important;
}

.stSelectbox label {
    color: var(--text-secondary) !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 0.875rem;
    font-weight: 500;
}

/* Number inputs */
.stNumberInput > div > div > input {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    color: var(--text-primary) !important;
    border-radius: 12px;
    font-family: 'JetBrains Mono', monospace !important;
}

.stNumberInput label {
    color: var(--text-secondary) !important;
    font-family: 'Outfit', sans-serif !important;
}

/* Text inputs */
.stTextInput > div > div > input {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    color: var(--text-primary) !important;
    border-radius: 12px;
    font-family: 'JetBrains Mono', monospace !important;
}

.stTextInput label {
    color: var(--text-secondary) !important;
    font-family: 'Outfit', sans-serif !important;
}

/* Expanders */
.streamlit-expanderHeader {
    font-family: 'Outfit', sans-serif !important;
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    color: var(--text-primary) !important;
    font-weight: 500;
}

/* Alerts and info boxes */
.stAlert {
    font-family: 'Outfit', sans-serif;
    border-radius: 12px;
    border: none;
}

[data-testid="stAlert"] {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
}

/* Dividers */
hr {
    border-color: var(--border-color) !important;
    margin: 2rem 0;
    opacity: 0.5;
}

/* Captions */
.stCaption {
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-muted) !important;
}

/* Custom card styling */
.metric-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 24px;
    transition: all 0.3s ease;
}

.metric-card:hover {
    border-color: var(--accent-primary);
    box-shadow: 0 0 30px var(--glow-primary);
}

/* Insight cards */
.insight-card {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.05) 100%);
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-radius: 12px;
    padding: 16px 20px;
    margin: 8px 0;
}

.insight-card.warning {
    background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(245, 158, 11, 0.05) 100%);
    border-color: rgba(245, 158, 11, 0.3);
}

.insight-card.success {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
    border-color: rgba(16, 185, 129, 0.3);
}

.insight-card.danger {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
    border-color: rgba(239, 68, 68, 0.3);
}

/* Status indicators */
.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 8px;
}

.status-dot.active { background: var(--success); box-shadow: 0 0 10px var(--success); }
.status-dot.warning { background: var(--warning); box-shadow: 0 0 10px var(--warning); }
.status-dot.danger { background: var(--danger); box-shadow: 0 0 10px var(--danger); }

/* Percentile badge */
.percentile-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 14px;
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    font-weight: 500;
}

/* Table styling for competition browser */
.competition-row {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 16px;
    margin: 8px 0;
    transition: all 0.2s ease;
}

.competition-row:hover {
    border-color: var(--accent-primary);
    transform: translateX(4px);
}

/* Scrollbar styling */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: var(--bg-secondary);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb {
    background: var(--bg-tertiary);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: var(--text-muted);
}

/* Toast notifications */
[data-testid="stToast"] {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    font-family: 'Outfit', sans-serif;
    border-radius: 12px;
}

/* Mobile responsiveness */
@media screen and (max-width: 768px) {
    .stApp h1 { font-size: 1.5rem !important; }
    
    .stTabs [data-baseweb="tab-list"] {
        overflow-x: auto;
        flex-wrap: nowrap;
        -webkit-overflow-scrolling: touch;
    }
    
    .stTabs [data-baseweb="tab"] {
        flex-shrink: 0;
        padding: 10px 16px;
        font-size: 0.85rem;
    }
    
    [data-testid="stMetric"] {
        padding: 16px;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 1.25rem !important;
    }
}

/* Animation for loading states */
@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 0 20px var(--glow-primary); }
    50% { box-shadow: 0 0 40px var(--glow-primary); }
}

.loading-pulse {
    animation: pulse-glow 2s ease-in-out infinite;
}
</style>
"""
