"""Cross-group benchmarking for competition analytics."""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import statistics

from .metrics import CompetitionMetrics


@dataclass
class BenchmarkComparison:
    """Comparison of a group's metrics against a benchmark distribution."""
    metric_name: str
    group_value: float
    benchmark_mean: float
    benchmark_median: float
    benchmark_std: float
    benchmark_min: float
    benchmark_max: float
    percentile: float  # Where group_value falls in benchmark distribution
    interpretation: str  # Human-readable interpretation


def calculate_percentile(value: float, distribution: List[float]) -> float:
    """Calculate what percentile a value falls at in a distribution."""
    if not distribution:
        return 50.0
    
    below_count = sum(1 for v in distribution if v < value)
    equal_count = sum(1 for v in distribution if v == value)
    
    # Use midpoint of equal values
    percentile = (below_count + equal_count / 2) / len(distribution) * 100
    return min(100, max(0, percentile))


def get_percentile_interpretation(percentile: float) -> Tuple[str, str]:
    """
    Get human-readable interpretation of a percentile.
    Returns (label, severity).
    """
    from config import PERCENTILE_LABELS
    
    for (low, high), (label, severity) in PERCENTILE_LABELS.items():
        if low <= percentile < high:
            return label, severity
    
    return "Average", "muted"


def compare_to_benchmark(
    group_metrics: List[CompetitionMetrics],
    benchmark_metrics: List[CompetitionMetrics]
) -> Dict[str, BenchmarkComparison]:
    """
    Compare a group's competition metrics against a benchmark group.
    
    Args:
        group_metrics: Metrics from the target group
        benchmark_metrics: Metrics from the benchmark group
    
    Returns:
        Dict mapping metric names to BenchmarkComparison objects
    """
    comparisons = {}
    
    # Metrics to compare
    metric_extractors = {
        "active_rate": lambda m: m.active_rate,
        "registration_rate": lambda m: m.registration_rate,
        "winner_margin": lambda m: m.winner_margin if m.winner_margin > 0 else None,
        "field_concentration": lambda m: m.field_concentration,
        "mean_gain": lambda m: m.mean_gain if m.mean_gain > 0 else None,
        "duration_hours": lambda m: m.duration_hours if m.duration_hours > 0 else None,
    }
    
    for metric_name, extractor in metric_extractors.items():
        # Extract values
        group_values = [extractor(m) for m in group_metrics]
        group_values = [v for v in group_values if v is not None]
        
        benchmark_values = [extractor(m) for m in benchmark_metrics]
        benchmark_values = [v for v in benchmark_values if v is not None]
        
        if not group_values or not benchmark_values:
            continue
        
        group_avg = statistics.mean(group_values)
        benchmark_mean = statistics.mean(benchmark_values)
        benchmark_median = statistics.median(benchmark_values)
        benchmark_std = statistics.stdev(benchmark_values) if len(benchmark_values) > 1 else 0
        
        # Calculate where group average falls in benchmark distribution
        percentile = calculate_percentile(group_avg, benchmark_values)
        label, severity = get_percentile_interpretation(percentile)
        
        comparisons[metric_name] = BenchmarkComparison(
            metric_name=metric_name,
            group_value=group_avg,
            benchmark_mean=benchmark_mean,
            benchmark_median=benchmark_median,
            benchmark_std=benchmark_std,
            benchmark_min=min(benchmark_values),
            benchmark_max=max(benchmark_values),
            percentile=percentile,
            interpretation=f"{label} ({percentile:.0f}th percentile)"
        )
    
    return comparisons


def generate_benchmark_summary(
    group_name: str,
    benchmark_name: str,
    comparisons: Dict[str, BenchmarkComparison]
) -> List[Dict]:
    """
    Generate human-readable summary of benchmark comparison.
    
    Returns list of insight dicts with type, metric, and description.
    """
    insights = []
    
    # Active rate comparison
    if "active_rate" in comparisons:
        comp = comparisons["active_rate"]
        if comp.percentile >= 75:
            insights.append({
                "type": "strength",
                "metric": "Active Rate",
                "description": f"{group_name}'s active rate ({comp.group_value:.1%}) is in the top quartile vs {benchmark_name}"
            })
        elif comp.percentile <= 25:
            insights.append({
                "type": "concern",
                "metric": "Active Rate", 
                "description": f"{group_name}'s active rate ({comp.group_value:.1%}) is below average vs {benchmark_name}"
            })
    
    # Winner margin comparison
    if "winner_margin" in comparisons:
        comp = comparisons["winner_margin"]
        if comp.group_value > comp.benchmark_mean * 1.5:
            insights.append({
                "type": "observation",
                "metric": "Winner Margin",
                "description": f"Competitions tend to be more decisive ({comp.group_value:.1f}x avg margin) than {benchmark_name} ({comp.benchmark_mean:.1f}x)"
            })
    
    # Registration rate comparison
    if "registration_rate" in comparisons:
        comp = comparisons["registration_rate"]
        if comp.percentile >= 75:
            insights.append({
                "type": "strength",
                "metric": "Registration",
                "description": f"Strong sign-up rates ({comp.group_value:.1%}) - top quartile for {benchmark_name}"
            })
        elif comp.percentile <= 25:
            insights.append({
                "type": "concern",
                "metric": "Registration",
                "description": f"Registration rate ({comp.group_value:.1%}) is low compared to {benchmark_name}"
            })
    
    return insights


def create_distribution_data(
    benchmark_metrics: List[CompetitionMetrics],
    metric_name: str,
    group_value: Optional[float] = None
) -> Dict:
    """
    Prepare data for distribution visualization.
    
    Returns dict with:
        - values: list of benchmark values
        - group_value: the target group's value (if provided)
        - stats: mean, median, std, min, max
    """
    extractors = {
        "active_rate": lambda m: m.active_rate,
        "registration_rate": lambda m: m.registration_rate,
        "winner_margin": lambda m: m.winner_margin if m.winner_margin > 0 else None,
        "field_concentration": lambda m: m.field_concentration,
        "mean_gain": lambda m: m.mean_gain if m.mean_gain > 0 else None,
    }
    
    extractor = extractors.get(metric_name, lambda m: None)
    values = [extractor(m) for m in benchmark_metrics]
    values = [v for v in values if v is not None]
    
    if not values:
        return {"values": [], "group_value": group_value, "stats": {}}
    
    return {
        "values": values,
        "group_value": group_value,
        "stats": {
            "mean": statistics.mean(values),
            "median": statistics.median(values),
            "std": statistics.stdev(values) if len(values) > 1 else 0,
            "min": min(values),
            "max": max(values),
            "count": len(values),
        }
    }


def compare_multiple_groups(
    groups_data: Dict[str, List[CompetitionMetrics]]
) -> Dict:
    """
    Compare metrics across multiple groups for side-by-side analysis.
    
    Args:
        groups_data: Dict mapping group names to their CompetitionMetrics lists
    
    Returns:
        Dict with comparison data for visualization
    """
    metrics_to_compare = [
        "active_rate", "registration_rate", "winner_margin", 
        "field_concentration", "mean_gain"
    ]
    
    comparison = {metric: {} for metric in metrics_to_compare}
    
    extractors = {
        "active_rate": lambda m: m.active_rate,
        "registration_rate": lambda m: m.registration_rate,
        "winner_margin": lambda m: m.winner_margin if m.winner_margin > 0 else None,
        "field_concentration": lambda m: m.field_concentration,
        "mean_gain": lambda m: m.mean_gain if m.mean_gain > 0 else None,
    }
    
    for group_name, metrics_list in groups_data.items():
        for metric_name in metrics_to_compare:
            extractor = extractors.get(metric_name)
            values = [extractor(m) for m in metrics_list]
            values = [v for v in values if v is not None]
            
            if values:
                comparison[metric_name][group_name] = {
                    "mean": statistics.mean(values),
                    "median": statistics.median(values),
                    "min": min(values),
                    "max": max(values),
                    "count": len(values),
                }
    
    return comparison
