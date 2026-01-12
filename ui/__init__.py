"""UI modules for Competition Analytics Dashboard."""

from .styles import MODERN_CSS
from .components import (
    render_stat_card,
    render_percentile_badge,
    render_insight_card,
    render_competition_row,
    render_competition_header,
    render_benchmark_comparison_card,
    render_sample_size_warning,
    render_api_status,
    render_loading_placeholder,
    render_empty_state,
)
from .charts import (
    create_active_rate_bars,
    create_registration_rate_bars,
    create_gap_vs_active_scatter,
    create_benchmark_histogram,
    create_gains_distribution,
    create_winner_margin_bars,
    create_radar_comparison,
    create_timeline_chart,
)
from .pages import (
    render_overview_page,
    render_browser_page,
    render_fatigue_page,
    render_dynamics_page,
    render_comparison_page,
)

__all__ = [
    # Styles
    "MODERN_CSS",
    # Components
    "render_stat_card",
    "render_percentile_badge",
    "render_insight_card",
    "render_competition_row",
    "render_competition_header",
    "render_benchmark_comparison_card",
    "render_sample_size_warning",
    "render_api_status",
    "render_loading_placeholder",
    "render_empty_state",
    # Charts
    "create_active_rate_bars",
    "create_registration_rate_bars",
    "create_gap_vs_active_scatter",
    "create_benchmark_histogram",
    "create_gains_distribution",
    "create_winner_margin_bars",
    "create_radar_comparison",
    "create_timeline_chart",
    # Pages
    "render_overview_page",
    "render_browser_page",
    "render_fatigue_page",
    "render_dynamics_page",
    "render_comparison_page",
]
