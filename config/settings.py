"""Application settings for Competition Analytics Dashboard v2.0.0."""

APP_VERSION = "2.0.0"
APP_TITLE = "Competition Analytics"
APP_ICON = "🏆"
APP_SUBTITLE = "Fatigue & Engagement Insights for OSRS Clans"

# WiseOldMan API
WOM_API_BASE = "https://api.wiseoldman.net/v2"
WOM_USER_AGENT = "Competition-Analytics-Dashboard/2.0"

# Default groups for analysis
DEFAULT_GROUP_ID = 11625  # User's clan (BepsBuds)
BENCHMARK_GROUPS = {
    "elevated": {
        "id": 6940,
        "name": "Elevated",
        "description": "Similar size, skilling-focused",
        "members": 130,
    },
    "cozy_corner": {
        "id": 423,
        "name": "The Cozy Corner", 
        "description": "Deep competition history",
        "members": 253,
    },
}

# Cache TTLs (seconds)
CACHE_TTL_GROUP = 900         # 15 minutes for group details
CACHE_TTL_COMPETITIONS = 600  # 10 minutes for competition list
CACHE_TTL_COMPETITION = 3600  # 1 hour for individual competition (immutable after end)
CACHE_TTL_BENCHMARK = 3600    # 1 hour for benchmark data

# Metric thresholds for health indicators
HEALTH_THRESHOLDS = {
    "active_rate": {
        "good": 0.6,      # 60%+ active rate is healthy
        "warning": 0.4,   # 40-60% is concerning
        "critical": 0.2,  # Below 40% is critical
    },
    "registration_rate": {
        "good": 0.5,
        "warning": 0.3,
        "critical": 0.15,
    },
    "winner_margin": {
        "healthy": 1.5,   # Winner 1.5x second place is normal
        "blowout": 3.0,   # 3x+ suggests potential discouragement
    },
}

# Competition metrics to display
SKILL_METRICS = [
    "overall", "attack", "defence", "strength", "hitpoints", "ranged", 
    "prayer", "magic", "cooking", "woodcutting", "fletching", "fishing",
    "firemaking", "crafting", "smithing", "mining", "herblore", "agility",
    "thieving", "slayer", "farming", "runecrafting", "hunter", "construction",
    "sailing",
]

BOSS_METRICS = [
    "abyssal_sire", "alchemical_hydra", "artio", "barrows_chests",
    "bryophyta", "callisto", "calvarion", "cerberus", "chambers_of_xeric",
    "chaos_elemental", "chaos_fanatic", "commander_zilyana", "corporeal_beast",
    "crazy_archaeologist", "dagannoth_prime", "dagannoth_rex", "dagannoth_supreme",
    "deranged_archaeologist", "duke_sucellus", "general_graardor", "giant_mole",
    "grotesque_guardians", "hespori", "kalphite_queen", "king_black_dragon",
    "kraken", "kreearra", "kril_tsutsaroth", "lunar_chests", "mimic", "nex",
    "nightmare", "phosanis_nightmare", "obor", "phantom_muspah", "sarachnis",
    "scorpia", "scurrius", "skotizo", "sol_heredit", "spindel", "tempoross",
    "the_gauntlet", "the_corrupted_gauntlet", "the_leviathan", "the_whisperer",
    "theatre_of_blood", "thermonuclear_smoke_devil", "tombs_of_amascut",
    "tombs_of_amascut_expert", "tzkal_zuk", "tztok_jad", "vardorvis", "venenatis",
    "vetion", "vorkath", "wintertodt", "zalcano", "zulrah",
]

ACTIVITY_METRICS = ["ehp", "ehb"]

# Chart color palette (modern, data-focused)
COLORS = {
    "primary": "#6366f1",      # Indigo
    "secondary": "#8b5cf6",    # Purple  
    "accent": "#06b6d4",       # Cyan
    "success": "#10b981",      # Emerald
    "warning": "#f59e0b",      # Amber
    "danger": "#ef4444",       # Red
    "muted": "#64748b",        # Slate
    "text": "#f1f5f9",         # Light slate
    "text_secondary": "#94a3b8",
    "bg": "#0f172a",           # Dark slate
    "bg_secondary": "#1e293b",
    "bg_tertiary": "#334155",
    "border": "#475569",
}

# Benchmark percentile ranges for interpretation
PERCENTILE_LABELS = {
    (0, 10): ("Bottom 10%", "danger"),
    (10, 25): ("Below Average", "warning"),
    (25, 50): ("Average", "muted"),
    (50, 75): ("Above Average", "primary"),
    (75, 90): ("Strong", "success"),
    (90, 100): ("Top 10%", "success"),
}
