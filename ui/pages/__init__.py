"""Page modules for Competition Analytics Dashboard."""

from .overview import render_overview_page
from .browser import render_browser_page
from .fatigue import render_fatigue_page
from .dynamics import render_dynamics_page
from .comparison import render_comparison_page

__all__ = [
    "render_overview_page",
    "render_browser_page",
    "render_fatigue_page",
    "render_dynamics_page",
    "render_comparison_page",
]
