"""Reusable UI components for Competition Analytics Dashboard."""

from typing import Optional, List, Dict
from config import COLORS


def render_stat_card(
    title: str, 
    value: str, 
    subtitle: Optional[str] = None,
    color: str = COLORS["primary"],
    icon: str = ""
) -> str:
    """Render a statistic display card."""
    subtitle_html = ""
    if subtitle:
        subtitle_html = f"""
        <div style="
            color: #64748b;
            font-family: 'Outfit', sans-serif;
            font-size: 0.75rem;
            margin-top: 6px;
        ">{subtitle}</div>
        """
    
    icon_html = ""
    if icon:
        icon_html = f'<span style="margin-right: 8px;">{icon}</span>'
    
    return f"""
    <div style="
        background: linear-gradient(135deg, #151c2c 0%, #111827 100%);
        border: 1px solid #2d3748;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        transition: all 0.3s ease;
    ">
        <div style="
            color: #94a3b8;
            font-family: 'Outfit', sans-serif;
            font-size: 0.75rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 10px;
        ">{icon_html}{title}</div>
        <div style="
            color: {color};
            font-family: 'JetBrains Mono', monospace;
            font-size: 1.75rem;
            font-weight: 600;
        ">{value}</div>
        {subtitle_html}
    </div>
    """


def render_percentile_badge(percentile: float, label: str) -> str:
    """Render a percentile indicator badge."""
    if percentile >= 75:
        bg_color = "rgba(16, 185, 129, 0.15)"
        text_color = "#10b981"
    elif percentile >= 50:
        bg_color = "rgba(99, 102, 241, 0.15)"
        text_color = "#6366f1"
    elif percentile >= 25:
        bg_color = "rgba(245, 158, 11, 0.15)"
        text_color = "#f59e0b"
    else:
        bg_color = "rgba(239, 68, 68, 0.15)"
        text_color = "#ef4444"
    
    return f"""
    <span style="
        display: inline-flex;
        align-items: center;
        padding: 6px 14px;
        border-radius: 20px;
        background: {bg_color};
        color: {text_color};
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
        font-weight: 500;
    ">{label} ({percentile:.0f}th)</span>
    """


def render_insight_card(
    insight_type: str,
    title: str,
    description: str,
    severity: str = "info"
) -> str:
    """Render an insight/observation card."""
    severity_styles = {
        "info": ("rgba(99, 102, 241, 0.1)", "rgba(99, 102, 241, 0.3)", "#6366f1"),
        "success": ("rgba(16, 185, 129, 0.1)", "rgba(16, 185, 129, 0.3)", "#10b981"),
        "warning": ("rgba(245, 158, 11, 0.1)", "rgba(245, 158, 11, 0.3)", "#f59e0b"),
        "danger": ("rgba(239, 68, 68, 0.1)", "rgba(239, 68, 68, 0.3)", "#ef4444"),
    }
    
    bg, border, accent = severity_styles.get(severity, severity_styles["info"])
    
    icon_map = {
        "strength": "💪",
        "concern": "⚠️",
        "observation": "🔍",
        "insufficient_data": "📊",
        "declining_engagement": "📉",
        "rapid_cadence": "⚡",
        "blowout_competitions": "🏆",
        "low_participation": "👥",
        "post_blowout_dropoff": "📉",
        "dominant_winner": "👑",
    }
    icon = icon_map.get(insight_type, "💡")
    
    return f"""
    <div style="
        background: linear-gradient(135deg, {bg} 0%, transparent 100%);
        border: 1px solid {border};
        border-left: 4px solid {accent};
        border-radius: 12px;
        padding: 16px 20px;
        margin: 10px 0;
    ">
        <div style="
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 6px;
        ">
            <span style="font-size: 1.1rem;">{icon}</span>
            <span style="
                color: {accent};
                font-family: 'Outfit', sans-serif;
                font-size: 0.9rem;
                font-weight: 600;
            ">{title}</span>
        </div>
        <div style="
            color: #94a3b8;
            font-family: 'Outfit', sans-serif;
            font-size: 0.85rem;
            line-height: 1.5;
            padding-left: 30px;
        ">{description}</div>
    </div>
    """


def render_competition_row(
    title: str,
    metric: str,
    date_str: str,
    participants: int,
    active_rate: float,
    winner: str,
    margin: float
) -> str:
    """Render a competition row for the browser."""
    # Color code active rate
    if active_rate >= 0.6:
        rate_color = "#10b981"
    elif active_rate >= 0.4:
        rate_color = "#f59e0b"
    else:
        rate_color = "#ef4444"
    
    return f"""
    <div style="
        background: #151c2c;
        border: 1px solid #2d3748;
        border-radius: 12px;
        padding: 16px 20px;
        margin: 8px 0;
        display: grid;
        grid-template-columns: 2fr 1fr 1fr 1fr 1fr 1fr;
        gap: 16px;
        align-items: center;
        transition: all 0.2s ease;
    ">
        <div>
            <div style="color: #f1f5f9; font-family: 'Outfit', sans-serif; font-weight: 500;">{title}</div>
            <div style="color: #64748b; font-size: 0.75rem; margin-top: 2px;">{metric.replace('_', ' ').title()}</div>
        </div>
        <div style="color: #94a3b8; font-family: 'Outfit', sans-serif; font-size: 0.85rem;">{date_str}</div>
        <div style="color: #f1f5f9; font-family: 'JetBrains Mono', monospace;">{participants}</div>
        <div style="color: {rate_color}; font-family: 'JetBrains Mono', monospace;">{active_rate:.0%}</div>
        <div style="color: #f1f5f9; font-family: 'Outfit', sans-serif; font-size: 0.85rem;">{winner}</div>
        <div style="color: #94a3b8; font-family: 'JetBrains Mono', monospace;">{margin:.1f}x</div>
    </div>
    """


def render_competition_header() -> str:
    """Render the header row for competition browser."""
    return """
    <div style="
        display: grid;
        grid-template-columns: 2fr 1fr 1fr 1fr 1fr 1fr;
        gap: 16px;
        padding: 12px 20px;
        color: #64748b;
        font-family: 'Outfit', sans-serif;
        font-size: 0.75rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        border-bottom: 1px solid #2d3748;
        margin-bottom: 8px;
    ">
        <div>Competition</div>
        <div>Date</div>
        <div>Participants</div>
        <div>Active Rate</div>
        <div>Winner</div>
        <div>Margin</div>
    </div>
    """


def render_benchmark_comparison_card(
    metric_name: str,
    group_value: float,
    benchmark_value: float,
    percentile: float,
    is_percentage: bool = True
) -> str:
    """Render a comparison card showing group vs benchmark."""
    # Format values
    if is_percentage:
        group_display = f"{group_value:.1%}"
        bench_display = f"{benchmark_value:.1%}"
    else:
        group_display = f"{group_value:.2f}"
        bench_display = f"{benchmark_value:.2f}"
    
    # Determine comparison color
    if percentile >= 60:
        comparison_color = "#10b981"
        comparison_icon = "↑"
    elif percentile <= 40:
        comparison_color = "#ef4444"
        comparison_icon = "↓"
    else:
        comparison_color = "#f59e0b"
        comparison_icon = "→"
    
    return f"""
    <div style="
        background: #151c2c;
        border: 1px solid #2d3748;
        border-radius: 12px;
        padding: 20px;
    ">
        <div style="
            color: #64748b;
            font-family: 'Outfit', sans-serif;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 12px;
        ">{metric_name.replace('_', ' ').title()}</div>
        
        <div style="display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 12px;">
            <div>
                <div style="color: #64748b; font-size: 0.7rem; margin-bottom: 2px;">Your Group</div>
                <div style="color: #f1f5f9; font-family: 'JetBrains Mono', monospace; font-size: 1.25rem; font-weight: 600;">
                    {group_display}
                </div>
            </div>
            <div style="color: {comparison_color}; font-size: 1.5rem;">{comparison_icon}</div>
            <div style="text-align: right;">
                <div style="color: #64748b; font-size: 0.7rem; margin-bottom: 2px;">Benchmark Avg</div>
                <div style="color: #94a3b8; font-family: 'JetBrains Mono', monospace; font-size: 1rem;">
                    {bench_display}
                </div>
            </div>
        </div>
        
        <div style="
            background: rgba(99, 102, 241, 0.1);
            border-radius: 8px;
            padding: 8px 12px;
            text-align: center;
        ">
            <span style="color: #6366f1; font-family: 'JetBrains Mono', monospace; font-size: 0.85rem;">
                {percentile:.0f}th percentile
            </span>
        </div>
    </div>
    """


def render_sample_size_warning(n: int, threshold: int = 10) -> str:
    """Render a warning about small sample size."""
    if n >= threshold:
        return ""
    
    return f"""
    <div style="
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, transparent 100%);
        border: 1px solid rgba(245, 158, 11, 0.3);
        border-radius: 12px;
        padding: 16px 20px;
        margin: 16px 0;
        display: flex;
        align-items: center;
        gap: 12px;
    ">
        <span style="font-size: 1.5rem;">⚠️</span>
        <div>
            <div style="color: #f59e0b; font-family: 'Outfit', sans-serif; font-weight: 600; margin-bottom: 4px;">
                Limited Data ({n} competitions)
            </div>
            <div style="color: #94a3b8; font-family: 'Outfit', sans-serif; font-size: 0.85rem;">
                Results are exploratory. Statistical patterns require more data points to validate.
            </div>
        </div>
    </div>
    """


def render_api_status(has_key: bool, rate_limit: str) -> str:
    """Render API status indicator."""
    if has_key:
        status_color = "#10b981"
        status_text = rate_limit
        icon = "✓"
    else:
        status_color = "#f59e0b"
        status_text = rate_limit
        icon = "!"
    
    return f"""
    <div style="
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 14px;
        background: rgba(17, 24, 39, 0.8);
        border: 1px solid #2d3748;
        border-radius: 10px;
        font-family: 'Outfit', sans-serif;
        font-size: 0.75rem;
    ">
        <span style="
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 18px;
            height: 18px;
            border-radius: 50%;
            background: {status_color}22;
            color: {status_color};
            font-weight: 600;
            font-size: 0.7rem;
        ">{icon}</span>
        <span style="color: #94a3b8;">API:</span>
        <span style="color: {status_color}; font-weight: 500;">{status_text}</span>
    </div>
    """


def render_loading_placeholder(message: str = "Loading...") -> str:
    """Render a loading placeholder."""
    return f"""
    <div style="
        background: #151c2c;
        border: 1px solid #2d3748;
        border-radius: 16px;
        padding: 40px;
        text-align: center;
    ">
        <div style="
            color: #6366f1;
            font-family: 'Outfit', sans-serif;
            font-size: 1rem;
            margin-bottom: 8px;
        ">⏳</div>
        <div style="
            color: #94a3b8;
            font-family: 'Outfit', sans-serif;
            font-size: 0.9rem;
        ">{message}</div>
    </div>
    """


def render_empty_state(title: str, description: str, icon: str = "📭") -> str:
    """Render an empty state message."""
    return f"""
    <div style="
        background: #151c2c;
        border: 1px solid #2d3748;
        border-radius: 16px;
        padding: 48px;
        text-align: center;
    ">
        <div style="font-size: 2.5rem; margin-bottom: 16px;">{icon}</div>
        <div style="
            color: #f1f5f9;
            font-family: 'Outfit', sans-serif;
            font-size: 1.1rem;
            font-weight: 500;
            margin-bottom: 8px;
        ">{title}</div>
        <div style="
            color: #64748b;
            font-family: 'Outfit', sans-serif;
            font-size: 0.9rem;
            max-width: 400px;
            margin: 0 auto;
        ">{description}</div>
    </div>
    """
