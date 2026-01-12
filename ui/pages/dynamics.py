"""Competition Dynamics page for Competition Analytics Dashboard."""

import streamlit as st
import pandas as pd
from typing import Dict, List

from analysis import identify_discouragement_patterns
from ui.components import render_insight_card, render_sample_size_warning
from ui.charts import create_winner_margin_bars, create_gains_distribution
from config import COLORS


def render_dynamics_page(metrics_list: List):
    """Render the Competition Dynamics page."""
    
    st.header("Competition Dynamics")
    
    st.markdown("""
    Analyze winner dominance and its potential effect on field engagement.
    High winner margins may discourage future participation.
    """)
    
    if len(metrics_list) < 2:
        st.markdown(
            render_sample_size_warning(len(metrics_list)),
            unsafe_allow_html=True
        )
        st.info("Need at least 2 competitions for dynamics analysis.")
        return
    
    st.divider()
    
    # Margin Analysis
    st.subheader("Winner Margin Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = create_winner_margin_bars(metrics_list)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Summary stats
        margins = [m.winner_margin for m in metrics_list if m.winner_margin > 0]
        
        if margins:
            avg_margin = sum(margins) / len(margins)
            max_margin = max(margins)
            blowouts = sum(1 for m in margins if m > 3.0)
            
            st.metric("Average Margin", f"{avg_margin:.2f}x")
            st.metric("Highest Margin", f"{max_margin:.2f}x")
            st.metric("Blowouts (>3x)", f"{blowouts}/{len(margins)}")
            
            if avg_margin > 2.5:
                st.warning("High average margin may indicate unbalanced competition")
            elif avg_margin < 1.5:
                st.success("Competitive field with close finishes")
    
    st.divider()
    
    # Field Concentration
    st.subheader("Field Concentration")
    st.caption("What percentage of total XP did the winner gain?")
    
    concentration_data = []
    for m in metrics_list:
        concentration_data.append({
            "Competition": m.title[:25] + "..." if len(m.title) > 25 else m.title,
            "Winner": m.winner_name,
            "Winner XP": m.winner_gain,
            "Total XP": m.total_gained,
            "Concentration": m.field_concentration,
        })
    
    df = pd.DataFrame(concentration_data)
    
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Competition": st.column_config.TextColumn("Competition", width="medium"),
            "Winner": st.column_config.TextColumn("Winner", width="small"),
            "Winner XP": st.column_config.NumberColumn("Winner XP", format="%,d"),
            "Total XP": st.column_config.NumberColumn("Total XP", format="%,d"),
            "Concentration": st.column_config.ProgressColumn(
                "Concentration",
                min_value=0,
                max_value=1,
                format="%.0f%%",
            ),
        }
    )
    
    st.divider()
    
    # Discouragement Analysis
    st.subheader("Discouragement Hypothesis")
    st.caption("Do blowout wins affect subsequent competition participation?")
    
    # Create table showing margin → next registration
    sequence_data = []
    for i, m in enumerate(metrics_list[:-1]):
        next_m = metrics_list[i + 1]
        reg_change = ((next_m.registration_rate - m.registration_rate) / m.registration_rate * 100) if m.registration_rate > 0 else 0
        
        sequence_data.append({
            "Competition": m.title[:20] + "..." if len(m.title) > 20 else m.title,
            "Margin": m.winner_margin,
            "Next Registration": next_m.registration_rate,
            "Change": reg_change,
        })
    
    if sequence_data:
        df_seq = pd.DataFrame(sequence_data)
        
        st.dataframe(
            df_seq,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Competition": st.column_config.TextColumn("Competition", width="medium"),
                "Margin": st.column_config.NumberColumn("Winner Margin", format="%.1fx"),
                "Next Registration": st.column_config.ProgressColumn(
                    "Next Reg Rate",
                    min_value=0,
                    max_value=1,
                    format="%.0f%%",
                ),
                "Change": st.column_config.NumberColumn(
                    "Reg Change %",
                    format="%+.0f%%",
                    help="Change in registration rate from this competition to next"
                ),
            }
        )
    
    st.divider()
    
    # Patterns
    st.subheader("Detected Patterns")
    
    patterns = identify_discouragement_patterns(metrics_list)
    
    if patterns:
        for pattern in patterns:
            if pattern["type"] == "post_blowout_dropoff":
                st.markdown(
                    render_insight_card(
                        "post_blowout_dropoff",
                        "Post-Blowout Drop",
                        pattern["description"],
                        "warning"
                    ),
                    unsafe_allow_html=True
                )
            elif pattern["type"] == "dominant_winner":
                st.markdown(
                    render_insight_card(
                        "dominant_winner",
                        "Dominant Winner",
                        pattern["description"],
                        "info"
                    ),
                    unsafe_allow_html=True
                )
    else:
        st.success("No clear discouragement patterns detected in current data.")
    
    st.divider()
    
    # Distribution Comparison
    st.subheader("Gains Distribution by Competition")
    st.caption("Compare how XP is distributed across participants")
    
    selected_comps = st.multiselect(
        "Select competitions to compare (max 3)",
        options=[m.title for m in metrics_list],
        max_selections=3
    )
    
    if selected_comps:
        cols = st.columns(len(selected_comps))
        
        for idx, title in enumerate(selected_comps):
            comp = next((m for m in metrics_list if m.title == title), None)
            if comp:
                with cols[idx]:
                    fig = create_gains_distribution(comp.gains_distribution, title[:20])
                    st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Select competitions above to compare their gains distributions.")
