"""Cross-Group Comparison page for Competition Analytics Dashboard."""

import streamlit as st
import pandas as pd
from typing import Dict, List, Optional

from analysis import compare_multiple_groups, calculate_aggregate_stats
from ui.charts import create_radar_comparison
from config import COLORS, BENCHMARK_GROUPS


def render_comparison_page(
    groups_data: Dict[str, Dict],
    groups_metrics: Dict[str, List]
):
    """
    Render the Cross-Group Comparison page.
    
    Args:
        groups_data: Dict mapping group names to their info dicts
        groups_metrics: Dict mapping group names to their CompetitionMetrics lists
    """
    
    st.header("Cross-Group Comparison")
    
    st.markdown("""
    Compare competition metrics across multiple clans to understand 
    relative performance and identify best practices.
    """)
    
    if len(groups_metrics) < 2:
        st.info("Load at least 2 groups to enable comparison. Add a benchmark group from the sidebar.")
        
        st.markdown("### Available Benchmark Groups")
        for key, info in BENCHMARK_GROUPS.items():
            st.markdown(f"""
            **{info['name']}** (ID: {info['id']})  
            {info['description']} • ~{info['members']} members
            """)
        return
    
    st.divider()
    
    # Summary table
    st.subheader("Summary Comparison")
    
    summary_data = []
    for group_name, metrics_list in groups_metrics.items():
        stats = calculate_aggregate_stats(metrics_list)
        group_info = groups_data.get(group_name, {})
        
        summary_data.append({
            "Group": group_name,
            "Members": group_info.get("memberCount", "?"),
            "Competitions": stats["count"],
            "Avg Active Rate": stats["avg_active_rate"],
            "Avg Registration": stats["avg_registration_rate"],
            "Avg Winner Margin": stats["avg_winner_margin"],
            "Total XP Gained": stats["total_gained"],
        })
    
    df = pd.DataFrame(summary_data)
    
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Group": st.column_config.TextColumn("Group", width="medium"),
            "Members": st.column_config.NumberColumn("Members", format="%d"),
            "Competitions": st.column_config.NumberColumn("Comps", format="%d"),
            "Avg Active Rate": st.column_config.ProgressColumn(
                "Avg Active",
                min_value=0,
                max_value=1,
                format="%.0f%%",
            ),
            "Avg Registration": st.column_config.ProgressColumn(
                "Avg Reg",
                min_value=0,
                max_value=1,
                format="%.0f%%",
            ),
            "Avg Winner Margin": st.column_config.NumberColumn("Avg Margin", format="%.2fx"),
            "Total XP Gained": st.column_config.NumberColumn("Total XP", format="%,d"),
        }
    )
    
    st.divider()
    
    # Radar comparison
    st.subheader("Multi-Metric Comparison")
    
    # Prepare data for radar chart
    comparison_data = compare_multiple_groups(groups_metrics)
    
    radar_data = {}
    for group_name in groups_metrics.keys():
        radar_data[group_name] = {}
        for metric_name, metric_values in comparison_data.items():
            if group_name in metric_values:
                radar_data[group_name][metric_name] = metric_values[group_name]
    
    fig = create_radar_comparison(radar_data)
    st.plotly_chart(fig, use_container_width=True)
    
    st.caption("""
    **Chart Notes:**
    - Active Rate and Registration Rate shown as-is (0-100%)
    - Winner Margin normalized to 0-1 scale (capped at 5x)
    - Field Concentration shown as percentage
    """)
    
    st.divider()
    
    # Detailed metric comparison
    st.subheader("Metric Deep Dive")
    
    metric_options = {
        "Active Rate": "active_rate",
        "Registration Rate": "registration_rate",
        "Winner Margin": "winner_margin",
        "Field Concentration": "field_concentration",
    }
    
    selected_metric_label = st.selectbox(
        "Select metric to compare",
        options=list(metric_options.keys())
    )
    
    selected_metric = metric_options[selected_metric_label]
    
    if selected_metric in comparison_data:
        metric_data = comparison_data[selected_metric]
        
        # Create comparison chart
        groups = []
        means = []
        mins = []
        maxs = []
        
        for group_name, values in metric_data.items():
            groups.append(group_name)
            means.append(values["mean"])
            mins.append(values["min"])
            maxs.append(values["max"])
        
        # Display as comparison table
        compare_df = pd.DataFrame({
            "Group": groups,
            "Mean": means,
            "Min": mins,
            "Max": maxs,
            "Range": [maxs[i] - mins[i] for i in range(len(groups))],
        })
        
        is_percentage = selected_metric in ["active_rate", "registration_rate", "field_concentration"]
        
        if is_percentage:
            compare_df["Mean"] = compare_df["Mean"].apply(lambda x: f"{x:.1%}")
            compare_df["Min"] = compare_df["Min"].apply(lambda x: f"{x:.1%}")
            compare_df["Max"] = compare_df["Max"].apply(lambda x: f"{x:.1%}")
            compare_df["Range"] = compare_df["Range"].apply(lambda x: f"{x:.1%}")
        else:
            compare_df["Mean"] = compare_df["Mean"].apply(lambda x: f"{x:.2f}")
            compare_df["Min"] = compare_df["Min"].apply(lambda x: f"{x:.2f}")
            compare_df["Max"] = compare_df["Max"].apply(lambda x: f"{x:.2f}")
            compare_df["Range"] = compare_df["Range"].apply(lambda x: f"{x:.2f}")
        
        st.dataframe(compare_df, use_container_width=True, hide_index=True)
    
    st.divider()
    
    # Takeaways
    st.subheader("Key Takeaways")
    
    # Generate insights
    insights = []
    
    # Find best/worst for each metric
    for metric_label, metric_name in metric_options.items():
        if metric_name in comparison_data:
            metric_data = comparison_data[metric_name]
            
            best_group = max(metric_data.items(), key=lambda x: x[1]["mean"])
            worst_group = min(metric_data.items(), key=lambda x: x[1]["mean"])
            
            # For winner margin, lower is better (more competitive)
            if metric_name == "winner_margin":
                best_group, worst_group = worst_group, best_group
            
            if best_group[0] != worst_group[0]:
                is_pct = metric_name in ["active_rate", "registration_rate", "field_concentration"]
                
                if is_pct:
                    insights.append(
                        f"**{metric_label}**: {best_group[0]} leads with {best_group[1]['mean']:.0%} "
                        f"vs {worst_group[0]} at {worst_group[1]['mean']:.0%}"
                    )
                else:
                    insights.append(
                        f"**{metric_label}**: {best_group[0]} {'lowest' if metric_name == 'winner_margin' else 'highest'} "
                        f"at {best_group[1]['mean']:.2f}"
                    )
    
    if insights:
        for insight in insights:
            st.markdown(f"- {insight}")
    else:
        st.info("Add more groups to generate comparison insights.")
