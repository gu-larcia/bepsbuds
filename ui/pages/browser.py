"""Competition Browser page for Competition Analytics Dashboard."""

import streamlit as st
import pandas as pd
from typing import Dict, List
from datetime import datetime

from ui.components import render_competition_header, render_competition_row
from ui.charts import create_gains_distribution
from config import COLORS


def render_browser_page(metrics_list: List, competitions_raw: List[Dict]):
    """Render the Competition Browser page."""
    
    st.header("Competition Browser")
    
    if not metrics_list:
        st.info("No competitions found for this group.")
        return
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Get unique metrics
        all_metrics = list(set(m.metric for m in metrics_list))
        metric_filter = st.multiselect(
            "Filter by Metric",
            options=all_metrics,
            format_func=lambda x: x.replace("_", " ").title()
        )
    
    with col2:
        sort_options = ["Date (Newest)", "Date (Oldest)", "Active Rate", "Participants", "Winner Margin"]
        sort_by = st.selectbox("Sort by", options=sort_options)
    
    with col3:
        min_participants = st.number_input(
            "Min Participants",
            min_value=0,
            max_value=100,
            value=0,
            help="Filter to competitions with at least this many participants"
        )
    
    # Apply filters
    filtered_metrics = metrics_list
    
    if metric_filter:
        filtered_metrics = [m for m in filtered_metrics if m.metric in metric_filter]
    
    if min_participants > 0:
        filtered_metrics = [m for m in filtered_metrics if m.participant_count >= min_participants]
    
    # Sort
    if sort_by == "Date (Newest)":
        filtered_metrics = sorted(
            filtered_metrics,
            key=lambda m: m.starts_at or datetime.min,
            reverse=True
        )
    elif sort_by == "Date (Oldest)":
        filtered_metrics = sorted(
            filtered_metrics,
            key=lambda m: m.starts_at or datetime.min
        )
    elif sort_by == "Active Rate":
        filtered_metrics = sorted(filtered_metrics, key=lambda m: m.active_rate, reverse=True)
    elif sort_by == "Participants":
        filtered_metrics = sorted(filtered_metrics, key=lambda m: m.participant_count, reverse=True)
    elif sort_by == "Winner Margin":
        filtered_metrics = sorted(filtered_metrics, key=lambda m: m.winner_margin, reverse=True)
    
    st.caption(f"Showing {len(filtered_metrics)} of {len(metrics_list)} competitions")
    
    st.divider()
    
    # Competition list as table
    if filtered_metrics:
        # Create DataFrame for display
        df_data = []
        for m in filtered_metrics:
            date_str = m.starts_at.strftime("%b %d, %Y") if m.starts_at else "N/A"
            df_data.append({
                "Competition": m.title,
                "Metric": m.metric.replace("_", " ").title(),
                "Date": date_str,
                "Participants": m.participant_count,
                "Active": m.active_count,
                "Active Rate": m.active_rate,
                "Winner": m.winner_name,
                "Margin": m.winner_margin,
                "Total Gained": m.total_gained,
            })
        
        df = pd.DataFrame(df_data)
        
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Competition": st.column_config.TextColumn("Competition", width="medium"),
                "Metric": st.column_config.TextColumn("Metric", width="small"),
                "Date": st.column_config.TextColumn("Date", width="small"),
                "Participants": st.column_config.NumberColumn("Participants", format="%d"),
                "Active": st.column_config.NumberColumn("Active", format="%d"),
                "Active Rate": st.column_config.ProgressColumn(
                    "Active Rate",
                    min_value=0,
                    max_value=1,
                    format="%.0f%%",
                ),
                "Winner": st.column_config.TextColumn("Winner", width="medium"),
                "Margin": st.column_config.NumberColumn("Margin", format="%.1fx"),
                "Total Gained": st.column_config.NumberColumn("Total XP", format="%,d"),
            }
        )
    
    st.divider()
    
    # Competition detail selector
    st.subheader("Competition Details")
    
    competition_options = {m.title: m for m in filtered_metrics}
    
    if competition_options:
        selected_title = st.selectbox(
            "Select a competition to view details",
            options=list(competition_options.keys())
        )
        
        if selected_title:
            selected = competition_options[selected_title]
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Participants", selected.participant_count)
            with col2:
                st.metric("Active", f"{selected.active_count} ({selected.active_rate:.0%})")
            with col3:
                st.metric("Duration", f"{selected.duration_hours:.0f}h")
            with col4:
                st.metric("Winner Margin", f"{selected.winner_margin:.1f}x")
            
            # Gains distribution
            if selected.gains_distribution:
                st.markdown("#### XP Gains Distribution")
                fig = create_gains_distribution(selected.gains_distribution, selected.title)
                st.plotly_chart(fig, use_container_width=True)
                
                # Stats
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Mean Gain", f"{selected.mean_gain:,.0f}")
                with col2:
                    st.metric("Median Gain", f"{selected.median_gain:,.0f}")
                with col3:
                    st.metric("Max Gain", f"{selected.max_gain:,.0f}")
                with col4:
                    st.metric("Min (Active)", f"{selected.min_gain:,.0f}")
