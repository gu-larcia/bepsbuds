"""Overview page for Competition Analytics Dashboard."""

import streamlit as st
from typing import Dict, List, Optional

from analysis import calculate_aggregate_stats, detect_fatigue_signals
from ui.components import (
    render_stat_card, render_insight_card, render_sample_size_warning
)
from ui.charts import create_timeline_chart, create_active_rate_bars
from config import COLORS


def render_overview_page(
    group_info: Dict,
    metrics_list: List,
    aggregate_stats: Dict
):
    """Render the Group Overview page."""
    
    st.header("Group Overview")
    
    # Group info header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader(group_info.get("name", "Unknown Group"))
        if group_info.get("description"):
            st.caption(group_info["description"][:200])
    with col2:
        st.link_button(
            "View on WOM →",
            f"https://wiseoldman.net/groups/{group_info.get('id', '')}",
            use_container_width=True
        )
    
    st.divider()
    
    # Sample size warning if needed
    if aggregate_stats["count"] < 10:
        st.markdown(
            render_sample_size_warning(aggregate_stats["count"]),
            unsafe_allow_html=True
        )
    
    # Key metrics row
    st.subheader("Competition Health Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(
            render_stat_card(
                "Competitions",
                str(aggregate_stats["count"]),
                f"{group_info.get('memberCount', '?')} members",
                COLORS["primary"],
                "🏆"
            ),
            unsafe_allow_html=True
        )
    
    with col2:
        rate_color = COLORS["success"] if aggregate_stats["avg_active_rate"] >= 0.5 else COLORS["warning"]
        st.markdown(
            render_stat_card(
                "Avg Active Rate",
                f"{aggregate_stats['avg_active_rate']:.0%}",
                f"Range: {aggregate_stats.get('min_active_rate', 0):.0%} - {aggregate_stats.get('max_active_rate', 0):.0%}",
                rate_color,
                "📊"
            ),
            unsafe_allow_html=True
        )
    
    with col3:
        reg_color = COLORS["success"] if aggregate_stats["avg_registration_rate"] >= 0.4 else COLORS["warning"]
        st.markdown(
            render_stat_card(
                "Avg Registration",
                f"{aggregate_stats['avg_registration_rate']:.0%}",
                f"Total: {aggregate_stats['total_participants']} sign-ups",
                reg_color,
                "✍️"
            ),
            unsafe_allow_html=True
        )
    
    with col4:
        margin_color = COLORS["success"] if aggregate_stats["avg_winner_margin"] < 2.5 else COLORS["warning"]
        st.markdown(
            render_stat_card(
                "Avg Winner Margin",
                f"{aggregate_stats['avg_winner_margin']:.1f}x",
                "1st place / 2nd place",
                margin_color,
                "🥇"
            ),
            unsafe_allow_html=True
        )
    
    st.divider()
    
    # Timeline chart
    if metrics_list:
        st.subheader("Engagement Timeline")
        fig = create_timeline_chart(metrics_list)
        st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Fatigue signals
    st.subheader("Observations & Signals")
    
    signals = detect_fatigue_signals(metrics_list)
    
    if signals:
        for signal in signals:
            severity_map = {
                "info": "info",
                "warning": "warning",
                "danger": "danger",
            }
            st.markdown(
                render_insight_card(
                    signal["type"],
                    signal["type"].replace("_", " ").title(),
                    signal["description"],
                    severity_map.get(signal.get("severity", "info"), "info")
                ),
                unsafe_allow_html=True
            )
    else:
        st.info("No significant fatigue signals detected with current data.")
    
    # Quick stats expander
    with st.expander("📈 Detailed Statistics"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total XP Gained", f"{aggregate_stats['total_gained']:,.0f}")
            st.metric("Avg Competition Duration", f"{aggregate_stats['avg_duration_hours']:.0f} hours")
        
        with col2:
            if aggregate_stats["avg_gap_hours"] > 0:
                st.metric("Avg Gap Between Comps", f"{aggregate_stats['avg_gap_hours']:.0f} hours")
            else:
                st.metric("Avg Gap Between Comps", "N/A")
            
            if aggregate_stats.get("active_rate_std", 0) > 0:
                st.metric("Active Rate Std Dev", f"{aggregate_stats['active_rate_std']:.1%}")
