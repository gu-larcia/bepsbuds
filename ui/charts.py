"""Plotly charts for Competition Analytics Dashboard."""

from typing import Dict, List, Optional
import plotly.graph_objects as go
import plotly.express as px
from config import COLORS

# Chart theme settings
CHART_TEMPLATE = {
    "paper_bgcolor": "rgba(0,0,0,0)",
    "plot_bgcolor": "rgba(0,0,0,0)",
    "font": {"family": "Outfit, sans-serif", "color": "#94a3b8"},
    "title": {"font": {"color": "#f1f5f9", "size": 16}},
}


def create_active_rate_bars(metrics_list: List, highlight_index: Optional[int] = None) -> go.Figure:
    """Create bar chart showing active rate per competition."""
    titles = [m.title[:20] + "..." if len(m.title) > 20 else m.title for m in metrics_list]
    rates = [m.active_rate * 100 for m in metrics_list]
    
    # Color bars based on rate
    colors = []
    for i, rate in enumerate(rates):
        if highlight_index is not None and i == highlight_index:
            colors.append(COLORS["accent"])
        elif rate >= 60:
            colors.append(COLORS["success"])
        elif rate >= 40:
            colors.append(COLORS["warning"])
        else:
            colors.append(COLORS["danger"])
    
    fig = go.Figure(data=[
        go.Bar(
            x=titles,
            y=rates,
            marker_color=colors,
            marker_line_color="#1f2937",
            marker_line_width=1,
            text=[f"{r:.0f}%" for r in rates],
            textposition="outside",
            textfont=dict(color="#f1f5f9", size=11, family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b><br>Active Rate: %{y:.1f}%<extra></extra>"
        )
    ])
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text="Active Participation Rate by Competition", x=0.5),
        xaxis=dict(
            title="",
            tickfont=dict(color="#94a3b8", size=10),
            tickangle=45,
            gridcolor="rgba(45,55,72,0.3)",
        ),
        yaxis=dict(
            title="Active Rate (%)",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
            range=[0, max(rates) * 1.2] if rates else [0, 100],
        ),
        height=380,
        margin=dict(l=50, r=20, t=60, b=100),
        showlegend=False,
    )
    
    # Add 50% reference line
    fig.add_hline(
        y=50, 
        line_dash="dash", 
        line_color="rgba(148, 163, 184, 0.4)",
        annotation_text="50% benchmark",
        annotation_position="right",
        annotation_font=dict(color="#64748b", size=10)
    )
    
    return fig


def create_registration_rate_bars(metrics_list: List) -> go.Figure:
    """Create bar chart showing registration rate per competition."""
    titles = [m.title[:20] + "..." if len(m.title) > 20 else m.title for m in metrics_list]
    rates = [m.registration_rate * 100 for m in metrics_list]
    
    colors = []
    for rate in rates:
        if rate >= 50:
            colors.append(COLORS["success"])
        elif rate >= 30:
            colors.append(COLORS["warning"])
        else:
            colors.append(COLORS["danger"])
    
    fig = go.Figure(data=[
        go.Bar(
            x=titles,
            y=rates,
            marker_color=colors,
            marker_line_color="#1f2937",
            marker_line_width=1,
            text=[f"{r:.0f}%" for r in rates],
            textposition="outside",
            textfont=dict(color="#f1f5f9", size=11, family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b><br>Registration: %{y:.1f}%<extra></extra>"
        )
    ])
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text="Registration Rate by Competition", x=0.5),
        xaxis=dict(
            title="",
            tickfont=dict(color="#94a3b8", size=10),
            tickangle=45,
            gridcolor="rgba(45,55,72,0.3)",
        ),
        yaxis=dict(
            title="Registration Rate (%)",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
            range=[0, max(rates) * 1.2] if rates else [0, 100],
        ),
        height=380,
        margin=dict(l=50, r=20, t=60, b=100),
    )
    
    return fig


def create_gap_vs_active_scatter(metrics_list: List) -> go.Figure:
    """Create scatter plot of gap since previous vs next active rate."""
    # Filter to competitions with gap data
    data_points = [
        (m.gap_since_previous, m.active_rate * 100, m.title)
        for m in metrics_list
        if m.gap_since_previous is not None and m.gap_since_previous > 0
    ]
    
    if not data_points:
        # Return empty figure with message
        fig = go.Figure()
        fig.add_annotation(
            text="Insufficient data for gap analysis",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(color="#64748b", size=14)
        )
        fig.update_layout(**CHART_TEMPLATE, height=380)
        return fig
    
    gaps, rates, titles = zip(*data_points)
    
    fig = go.Figure(data=[
        go.Scatter(
            x=gaps,
            y=rates,
            mode="markers+text",
            marker=dict(
                size=14,
                color=COLORS["primary"],
                line=dict(width=2, color="#1f2937"),
            ),
            text=[t[:15] + "..." if len(t) > 15 else t for t in titles],
            textposition="top center",
            textfont=dict(color="#94a3b8", size=9),
            hovertemplate="<b>%{text}</b><br>Gap: %{x:.0f}hrs<br>Active Rate: %{y:.1f}%<extra></extra>"
        )
    ])
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text="Recovery Time vs Engagement", x=0.5),
        xaxis=dict(
            title="Hours Since Previous Competition",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        yaxis=dict(
            title="Active Rate (%)",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        height=380,
        margin=dict(l=60, r=20, t=60, b=60),
    )
    
    return fig


def create_benchmark_histogram(
    benchmark_values: List[float],
    group_value: Optional[float] = None,
    metric_name: str = "Metric",
    is_percentage: bool = True
) -> go.Figure:
    """Create histogram of benchmark distribution with group value overlay."""
    fig = go.Figure()
    
    # Benchmark histogram
    fig.add_trace(go.Histogram(
        x=benchmark_values,
        nbinsx=20,
        marker_color="rgba(99, 102, 241, 0.4)",
        marker_line_color=COLORS["primary"],
        marker_line_width=1,
        name="Benchmark Distribution",
        hovertemplate="Range: %{x}<br>Count: %{y}<extra></extra>"
    ))
    
    # Add group value as vertical line
    if group_value is not None:
        fig.add_vline(
            x=group_value,
            line_width=3,
            line_dash="solid",
            line_color=COLORS["accent"],
            annotation_text=f"Your Group: {group_value:.1%}" if is_percentage else f"Your Group: {group_value:.2f}",
            annotation_position="top",
            annotation_font=dict(color=COLORS["accent"], size=12, family="JetBrains Mono"),
        )
    
    # Format axis based on type
    if is_percentage:
        tickformat = ".0%"
    else:
        tickformat = ".2f"
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text=f"{metric_name} Distribution (Benchmark)", x=0.5),
        xaxis=dict(
            title=metric_name,
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
            tickformat=tickformat,
        ),
        yaxis=dict(
            title="Count",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        height=380,
        margin=dict(l=50, r=20, t=60, b=60),
        showlegend=False,
        bargap=0.05,
    )
    
    return fig


def create_gains_distribution(gains: List[float], competition_title: str) -> go.Figure:
    """Create histogram of gains distribution for a single competition."""
    # Filter out zeros for cleaner visualization
    active_gains = [g for g in gains if g > 0]
    
    if not active_gains:
        fig = go.Figure()
        fig.add_annotation(
            text="No active participants",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(color="#64748b", size=14)
        )
        fig.update_layout(**CHART_TEMPLATE, height=340)
        return fig
    
    fig = go.Figure(data=[
        go.Histogram(
            x=active_gains,
            nbinsx=15,
            marker_color=COLORS["primary"],
            marker_line_color="#1f2937",
            marker_line_width=1,
            hovertemplate="XP Range: %{x}<br>Players: %{y}<extra></extra>"
        )
    ])
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text=f"Gains Distribution: {competition_title[:30]}", x=0.5),
        xaxis=dict(
            title="XP Gained",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
            tickformat=",",
        ),
        yaxis=dict(
            title="Number of Players",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        height=340,
        margin=dict(l=50, r=20, t=60, b=60),
    )
    
    return fig


def create_winner_margin_bars(metrics_list: List) -> go.Figure:
    """Create bar chart of winner margins."""
    titles = [m.title[:20] + "..." if len(m.title) > 20 else m.title for m in metrics_list]
    margins = [m.winner_margin for m in metrics_list]
    
    # Color by margin severity
    colors = []
    for margin in margins:
        if margin > 3.0:
            colors.append(COLORS["danger"])
        elif margin > 2.0:
            colors.append(COLORS["warning"])
        else:
            colors.append(COLORS["success"])
    
    fig = go.Figure(data=[
        go.Bar(
            x=titles,
            y=margins,
            marker_color=colors,
            marker_line_color="#1f2937",
            marker_line_width=1,
            text=[f"{m:.1f}x" for m in margins],
            textposition="outside",
            textfont=dict(color="#f1f5f9", size=11, family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b><br>Margin: %{y:.2f}x<extra></extra>"
        )
    ])
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text="Winner Margin by Competition", x=0.5),
        xaxis=dict(
            title="",
            tickfont=dict(color="#94a3b8", size=10),
            tickangle=45,
            gridcolor="rgba(45,55,72,0.3)",
        ),
        yaxis=dict(
            title="Margin (Winner / 2nd Place)",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        height=380,
        margin=dict(l=60, r=20, t=60, b=100),
    )
    
    # Add "blowout" threshold line
    fig.add_hline(
        y=3.0,
        line_dash="dash",
        line_color="rgba(239, 68, 68, 0.5)",
        annotation_text="Blowout threshold",
        annotation_position="right",
        annotation_font=dict(color="#ef4444", size=10)
    )
    
    return fig


def create_radar_comparison(groups_data: Dict[str, Dict]) -> go.Figure:
    """Create radar chart comparing multiple groups."""
    metrics = ["active_rate", "registration_rate", "winner_margin", "field_concentration"]
    metric_labels = ["Active Rate", "Registration", "Winner Margin", "Concentration"]
    
    fig = go.Figure()
    
    colors = [COLORS["primary"], COLORS["accent"], COLORS["secondary"]]
    
    for idx, (group_name, metrics_dict) in enumerate(groups_data.items()):
        values = []
        for metric in metrics:
            if metric in metrics_dict:
                val = metrics_dict[metric].get("mean", 0)
                # Normalize to 0-1 scale for comparison
                if metric in ["active_rate", "registration_rate"]:
                    values.append(val)  # Already 0-1
                elif metric == "winner_margin":
                    values.append(min(val / 5, 1))  # Cap at 5x
                else:
                    values.append(val)
            else:
                values.append(0)
        
        # Close the radar shape
        values.append(values[0])
        labels = metric_labels + [metric_labels[0]]
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=labels,
            fill="toself",
            fillcolor=f"rgba({int(colors[idx % len(colors)][1:3], 16)}, {int(colors[idx % len(colors)][3:5], 16)}, {int(colors[idx % len(colors)][5:7], 16)}, 0.2)",
            line=dict(color=colors[idx % len(colors)], width=2),
            name=group_name,
        ))
    
    fig.update_layout(
        **CHART_TEMPLATE,
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                tickfont=dict(color="#64748b", size=9),
                gridcolor="rgba(45,55,72,0.5)",
            ),
            angularaxis=dict(
                tickfont=dict(color="#94a3b8", size=11),
                gridcolor="rgba(45,55,72,0.5)",
            ),
            bgcolor="rgba(0,0,0,0)",
        ),
        height=450,
        margin=dict(l=60, r=60, t=40, b=40),
        legend=dict(
            font=dict(color="#f1f5f9", size=11),
            bgcolor="rgba(21,28,44,0.8)",
            bordercolor="#2d3748",
            borderwidth=1,
        ),
        showlegend=True,
    )
    
    return fig


def create_timeline_chart(metrics_list: List) -> go.Figure:
    """Create timeline showing competitions over time with engagement."""
    if not metrics_list:
        fig = go.Figure()
        fig.add_annotation(
            text="No competition data",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(color="#64748b", size=14)
        )
        fig.update_layout(**CHART_TEMPLATE, height=300)
        return fig
    
    dates = [m.starts_at for m in metrics_list if m.starts_at]
    active_rates = [m.active_rate * 100 for m in metrics_list if m.starts_at]
    titles = [m.title for m in metrics_list if m.starts_at]
    
    if not dates:
        return create_timeline_chart([])
    
    fig = go.Figure()
    
    # Area fill
    fig.add_trace(go.Scatter(
        x=dates,
        y=active_rates,
        fill="tozeroy",
        fillcolor="rgba(99, 102, 241, 0.15)",
        line=dict(color=COLORS["primary"], width=2),
        mode="lines",
        hoverinfo="skip",
    ))
    
    # Points
    fig.add_trace(go.Scatter(
        x=dates,
        y=active_rates,
        mode="markers",
        marker=dict(
            size=12,
            color=COLORS["primary"],
            line=dict(width=2, color="#1f2937"),
        ),
        text=titles,
        hovertemplate="<b>%{text}</b><br>Date: %{x|%b %d, %Y}<br>Active: %{y:.0f}%<extra></extra>",
    ))
    
    fig.update_layout(
        **CHART_TEMPLATE,
        title=dict(text="Engagement Over Time", x=0.5),
        xaxis=dict(
            title="",
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
        ),
        yaxis=dict(
            title="Active Rate (%)",
            title_font=dict(color="#94a3b8", size=11),
            tickfont=dict(color="#94a3b8", size=10),
            gridcolor="rgba(45,55,72,0.3)",
            range=[0, 100],
        ),
        height=300,
        margin=dict(l=50, r=20, t=50, b=40),
        showlegend=False,
    )
    
    return fig
