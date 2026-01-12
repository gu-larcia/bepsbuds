"""Fatigue Analysis page for Competition Analytics Dashboard."""

import streamlit as st
from typing import Dict, List, Optional

from analysis import (
    compare_to_benchmark,
    generate_benchmark_summary,
    create_distribution_data,
    calculate_aggregate_stats,
)
from ui.components import (
    render_insight_card,
    render_benchmark_comparison_card,
    render_sample_size_warning,
)
from ui.charts import (
    create_active_rate_bars,
    create_registration_rate_bars,
    create_gap_vs_active_scatter,
    create_benchmark_histogram,
)
from config import COLORS, BENCHMARK_GROUPS


def render_fatigue_page(
    group_name: str,
    metrics_list: List,
    benchmark_metrics: Optional[List] = None,
    benchmark_name: str = "Benchmark"
):
    """Render the Fatigue Analysis page."""
    
    st.header("Fatigue Analysis")
    
    st.markdown("""
    Analyze engagement patterns over time to identify potential fatigue. 
    Compare your group's performance against benchmark clans.
    """)
    
    # Sample size warning
    if len(metrics_list) < 10:
        st.markdown(
            render_sample_size_warning(len(metrics_list)),
            unsafe_allow_html=True
        )
    
    st.divider()
    
    # Your Group Panel
    st.subheader(f"📊 {group_name} Engagement Patterns")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Active Participation Rate")
        fig = create_active_rate_bars(metrics_list)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Registration Rate")
        fig = create_registration_rate_bars(metrics_list)
        st.plotly_chart(fig, use_container_width=True)
    
    # Gap analysis
    st.markdown("#### Recovery Time Analysis")
    st.caption("Does longer rest between competitions improve engagement?")
    fig = create_gap_vs_active_scatter(metrics_list)
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Benchmark Comparison Panel
    if benchmark_metrics:
        st.subheader(f"📈 Benchmark Comparison: vs {benchmark_name}")
        
        # Calculate comparisons
        comparisons = compare_to_benchmark(metrics_list, benchmark_metrics)
        
        # Aggregate stats for your group
        group_stats = calculate_aggregate_stats(metrics_list)
        benchmark_stats = calculate_aggregate_stats(benchmark_metrics)
        
        # Comparison cards
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if "active_rate" in comparisons:
                comp = comparisons["active_rate"]
                st.markdown(
                    render_benchmark_comparison_card(
                        "Active Rate",
                        comp.group_value,
                        comp.benchmark_mean,
                        comp.percentile,
                        is_percentage=True
                    ),
                    unsafe_allow_html=True
                )
        
        with col2:
            if "registration_rate" in comparisons:
                comp = comparisons["registration_rate"]
                st.markdown(
                    render_benchmark_comparison_card(
                        "Registration Rate",
                        comp.group_value,
                        comp.benchmark_mean,
                        comp.percentile,
                        is_percentage=True
                    ),
                    unsafe_allow_html=True
                )
        
        with col3:
            if "winner_margin" in comparisons:
                comp = comparisons["winner_margin"]
                st.markdown(
                    render_benchmark_comparison_card(
                        "Winner Margin",
                        comp.group_value,
                        comp.benchmark_mean,
                        comp.percentile,
                        is_percentage=False
                    ),
                    unsafe_allow_html=True
                )
        
        st.divider()
        
        # Distribution visualizations
        st.markdown("#### Distribution Analysis")
        st.caption(f"How does {group_name} compare to {benchmark_name}'s distribution?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Active rate distribution
            dist_data = create_distribution_data(
                benchmark_metrics,
                "active_rate",
                group_stats["avg_active_rate"]
            )
            fig = create_benchmark_histogram(
                dist_data["values"],
                dist_data["group_value"],
                "Active Rate",
                is_percentage=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Registration rate distribution
            dist_data = create_distribution_data(
                benchmark_metrics,
                "registration_rate",
                group_stats["avg_registration_rate"]
            )
            fig = create_benchmark_histogram(
                dist_data["values"],
                dist_data["group_value"],
                "Registration Rate",
                is_percentage=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # Insights
        st.markdown("#### Key Insights")
        
        insights = generate_benchmark_summary(group_name, benchmark_name, comparisons)
        
        if insights:
            for insight in insights:
                severity_map = {
                    "strength": "success",
                    "concern": "warning",
                    "observation": "info",
                }
                st.markdown(
                    render_insight_card(
                        insight["type"],
                        insight["metric"],
                        insight["description"],
                        severity_map.get(insight["type"], "info")
                    ),
                    unsafe_allow_html=True
                )
        else:
            st.info("No significant differences detected from benchmark.")
        
        # Benchmark info
        with st.expander("ℹ️ About the Benchmark"):
            st.markdown(f"""
            **{benchmark_name}** statistics:
            - Competitions analyzed: {benchmark_stats['count']}
            - Average active rate: {benchmark_stats['avg_active_rate']:.1%}
            - Average registration rate: {benchmark_stats['avg_registration_rate']:.1%}
            - Average winner margin: {benchmark_stats['avg_winner_margin']:.2f}x
            """)
    
    else:
        st.info("Load a benchmark group to enable comparison analysis.")
        
        st.markdown("### Available Benchmark Groups")
        
        for key, info in BENCHMARK_GROUPS.items():
            st.markdown(f"""
            **{info['name']}** (ID: {info['id']})  
            {info['description']} • ~{info['members']} members
            """)
