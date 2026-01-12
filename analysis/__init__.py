"""Analysis modules for competition metrics and benchmarking."""

from .metrics import (
    CompetitionMetrics,
    calculate_competition_metrics,
    analyze_competition_sequence,
    calculate_aggregate_stats,
    detect_fatigue_signals,
    identify_discouragement_patterns,
)
from .benchmark import (
    BenchmarkComparison,
    calculate_percentile,
    get_percentile_interpretation,
    compare_to_benchmark,
    generate_benchmark_summary,
    create_distribution_data,
    compare_multiple_groups,
)

__all__ = [
    "CompetitionMetrics",
    "calculate_competition_metrics",
    "analyze_competition_sequence",
    "calculate_aggregate_stats",
    "detect_fatigue_signals",
    "identify_discouragement_patterns",
    "BenchmarkComparison",
    "calculate_percentile",
    "get_percentile_interpretation",
    "compare_to_benchmark",
    "generate_benchmark_summary",
    "create_distribution_data",
    "compare_multiple_groups",
]
