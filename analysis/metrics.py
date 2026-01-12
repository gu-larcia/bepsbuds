"""Competition metrics calculation for fatigue and engagement analysis."""

from typing import Dict, List, Optional, Tuple
from datetime import datetime, timezone
from dataclasses import dataclass
import statistics


@dataclass
class CompetitionMetrics:
    """Computed metrics for a single competition."""
    competition_id: int
    title: str
    metric: str
    comp_type: str
    starts_at: Optional[datetime]
    ends_at: Optional[datetime]
    
    # Participation metrics
    participant_count: int
    group_member_count: int
    active_count: int  # Players who gained > 0
    
    # Rates
    registration_rate: float  # participant_count / group_member_count
    active_rate: float        # active_count / participant_count
    
    # Gain statistics
    total_gained: float
    mean_gain: float          # Among active participants only
    median_gain: float
    max_gain: float
    min_gain: float           # Among active participants
    
    # Competition dynamics
    winner_name: str
    winner_gain: float
    second_place_gain: float
    winner_margin: float      # winner / second place
    field_concentration: float  # winner / total (Gini-like)
    
    # Timing
    duration_hours: float
    gap_since_previous: Optional[float]  # Hours since previous comp ended
    
    # Raw data for distribution analysis
    gains_distribution: List[float]


def calculate_competition_metrics(
    competition: Dict,
    group_member_count: int,
    previous_end_time: Optional[datetime] = None
) -> CompetitionMetrics:
    """
    Calculate all metrics for a single competition.
    
    Args:
        competition: Full competition dict from API with participations
        group_member_count: Total members in the group
        previous_end_time: When the previous competition ended (for gap calculation)
    
    Returns:
        CompetitionMetrics with all computed values
    """
    from services import parse_wom_datetime
    
    participations = competition.get("participations", [])
    participant_count = len(participations)
    
    # Parse times
    starts_at = parse_wom_datetime(competition.get("startsAt"))
    ends_at = parse_wom_datetime(competition.get("endsAt"))
    
    # Extract gains
    gains = []
    for p in participations:
        progress = p.get("progress", {})
        gained = progress.get("gained", 0) or 0
        gains.append(gained)
    
    # Sort descending for ranking
    gains_sorted = sorted(gains, reverse=True)
    active_gains = [g for g in gains if g > 0]
    
    # Calculate rates
    registration_rate = participant_count / group_member_count if group_member_count > 0 else 0
    active_count = len(active_gains)
    active_rate = active_count / participant_count if participant_count > 0 else 0
    
    # Gain statistics (among active participants only)
    total_gained = sum(gains)
    mean_gain = statistics.mean(active_gains) if active_gains else 0
    median_gain = statistics.median(active_gains) if active_gains else 0
    max_gain = max(gains) if gains else 0
    min_active_gain = min(active_gains) if active_gains else 0
    
    # Winner analysis
    winner_name = "N/A"
    winner_gain = 0
    second_place_gain = 0
    
    if participations:
        # Sort by gained descending
        sorted_participants = sorted(
            participations,
            key=lambda p: p.get("progress", {}).get("gained", 0) or 0,
            reverse=True
        )
        
        if sorted_participants:
            winner = sorted_participants[0]
            winner_name = winner.get("player", {}).get("displayName", "Unknown")
            winner_gain = winner.get("progress", {}).get("gained", 0) or 0
            
            if len(sorted_participants) > 1:
                second_place_gain = sorted_participants[1].get("progress", {}).get("gained", 0) or 0
    
    # Competition dynamics
    winner_margin = winner_gain / second_place_gain if second_place_gain > 0 else float("inf")
    field_concentration = winner_gain / total_gained if total_gained > 0 else 0
    
    # Duration
    duration_hours = 0
    if starts_at and ends_at:
        duration_hours = (ends_at - starts_at).total_seconds() / 3600
    
    # Gap since previous
    gap_since_previous = None
    if previous_end_time and starts_at:
        if previous_end_time.tzinfo is None:
            previous_end_time = previous_end_time.replace(tzinfo=timezone.utc)
        if starts_at.tzinfo is None:
            starts_at = starts_at.replace(tzinfo=timezone.utc)
        gap_since_previous = (starts_at - previous_end_time).total_seconds() / 3600
    
    return CompetitionMetrics(
        competition_id=competition.get("id", 0),
        title=competition.get("title", "Unknown"),
        metric=competition.get("metric", "unknown"),
        comp_type=competition.get("type", "classic"),
        starts_at=starts_at,
        ends_at=ends_at,
        participant_count=participant_count,
        group_member_count=group_member_count,
        active_count=active_count,
        registration_rate=registration_rate,
        active_rate=active_rate,
        total_gained=total_gained,
        mean_gain=mean_gain,
        median_gain=median_gain,
        max_gain=max_gain,
        min_gain=min_active_gain,
        winner_name=winner_name,
        winner_gain=winner_gain,
        second_place_gain=second_place_gain,
        winner_margin=winner_margin if winner_margin != float("inf") else 0,
        field_concentration=field_concentration,
        duration_hours=duration_hours,
        gap_since_previous=gap_since_previous,
        gains_distribution=gains_sorted,
    )


def analyze_competition_sequence(
    competitions: List[Dict],
    group_member_count: int
) -> List[CompetitionMetrics]:
    """
    Analyze a sequence of competitions in chronological order.
    
    Args:
        competitions: List of full competition dicts (with participations)
        group_member_count: Total members in the group
    
    Returns:
        List of CompetitionMetrics in chronological order
    """
    from services import parse_wom_datetime
    
    # Sort by start time
    sorted_comps = sorted(
        competitions,
        key=lambda c: parse_wom_datetime(c.get("startsAt")) or datetime.min.replace(tzinfo=timezone.utc)
    )
    
    metrics_list = []
    previous_end_time = None
    
    for comp in sorted_comps:
        metrics = calculate_competition_metrics(comp, group_member_count, previous_end_time)
        metrics_list.append(metrics)
        previous_end_time = metrics.ends_at
    
    return metrics_list


def calculate_aggregate_stats(metrics_list: List[CompetitionMetrics]) -> Dict:
    """
    Calculate aggregate statistics across all competitions.
    
    Returns dict with averages, ranges, and trends.
    """
    if not metrics_list:
        return {
            "count": 0,
            "avg_active_rate": 0,
            "avg_registration_rate": 0,
            "avg_winner_margin": 0,
            "avg_duration_hours": 0,
            "avg_gap_hours": 0,
            "total_participants": 0,
            "total_gained": 0,
        }
    
    active_rates = [m.active_rate for m in metrics_list]
    registration_rates = [m.registration_rate for m in metrics_list]
    winner_margins = [m.winner_margin for m in metrics_list if m.winner_margin > 0]
    durations = [m.duration_hours for m in metrics_list if m.duration_hours > 0]
    gaps = [m.gap_since_previous for m in metrics_list if m.gap_since_previous is not None]
    
    return {
        "count": len(metrics_list),
        "avg_active_rate": statistics.mean(active_rates) if active_rates else 0,
        "avg_registration_rate": statistics.mean(registration_rates) if registration_rates else 0,
        "avg_winner_margin": statistics.mean(winner_margins) if winner_margins else 0,
        "avg_duration_hours": statistics.mean(durations) if durations else 0,
        "avg_gap_hours": statistics.mean(gaps) if gaps else 0,
        "total_participants": sum(m.participant_count for m in metrics_list),
        "total_gained": sum(m.total_gained for m in metrics_list),
        "min_active_rate": min(active_rates) if active_rates else 0,
        "max_active_rate": max(active_rates) if active_rates else 0,
        "active_rate_std": statistics.stdev(active_rates) if len(active_rates) > 1 else 0,
    }


def detect_fatigue_signals(metrics_list: List[CompetitionMetrics]) -> List[Dict]:
    """
    Identify potential fatigue signals in the competition sequence.
    
    Returns list of observations with type, severity, and description.
    """
    signals = []
    
    if len(metrics_list) < 2:
        signals.append({
            "type": "insufficient_data",
            "severity": "info",
            "description": f"Only {len(metrics_list)} competition(s) - need more data for fatigue analysis"
        })
        return signals
    
    # Check for declining active rate trend
    active_rates = [m.active_rate for m in metrics_list]
    if len(active_rates) >= 3:
        # Simple trend: compare first half avg to second half avg
        mid = len(active_rates) // 2
        first_half_avg = statistics.mean(active_rates[:mid])
        second_half_avg = statistics.mean(active_rates[mid:])
        
        if second_half_avg < first_half_avg * 0.8:  # 20%+ decline
            signals.append({
                "type": "declining_engagement",
                "severity": "warning",
                "description": f"Active rate declined from {first_half_avg:.1%} to {second_half_avg:.1%}"
            })
    
    # Check for very short gaps
    short_gap_count = sum(
        1 for m in metrics_list 
        if m.gap_since_previous is not None and m.gap_since_previous < 48
    )
    if short_gap_count > len(metrics_list) * 0.5:
        signals.append({
            "type": "rapid_cadence",
            "severity": "info",
            "description": f"{short_gap_count} competitions had <48hr gap from previous"
        })
    
    # Check for blowout competitions
    blowouts = [m for m in metrics_list if m.winner_margin > 3.0]
    if blowouts:
        signals.append({
            "type": "blowout_competitions",
            "severity": "info",
            "description": f"{len(blowouts)} competition(s) had winner margin >3x"
        })
    
    # Check for low active rates
    low_active = [m for m in metrics_list if m.active_rate < 0.4]
    if low_active:
        signals.append({
            "type": "low_participation",
            "severity": "warning" if len(low_active) > len(metrics_list) * 0.5 else "info",
            "description": f"{len(low_active)} competition(s) had <40% active participation"
        })
    
    return signals


def identify_discouragement_patterns(metrics_list: List[CompetitionMetrics]) -> List[Dict]:
    """
    Look for patterns suggesting winner dominance discourages participation.
    
    Returns observations about potential discouragement effects.
    """
    patterns = []
    
    if len(metrics_list) < 2:
        return patterns
    
    # After high-margin wins, check next competition's registration rate
    for i, m in enumerate(metrics_list[:-1]):
        next_m = metrics_list[i + 1]
        
        if m.winner_margin > 3.0 and next_m.registration_rate < m.registration_rate * 0.85:
            patterns.append({
                "type": "post_blowout_dropoff",
                "competition": m.title,
                "winner_margin": m.winner_margin,
                "next_registration_change": (next_m.registration_rate - m.registration_rate) / m.registration_rate * 100,
                "description": f"After {m.title} (margin: {m.winner_margin:.1f}x), registration dropped {abs(next_m.registration_rate - m.registration_rate) / m.registration_rate * 100:.0f}%"
            })
    
    # Check for repeat winners
    winners = [m.winner_name for m in metrics_list]
    winner_counts = {}
    for w in winners:
        winner_counts[w] = winner_counts.get(w, 0) + 1
    
    dominant_winners = [(w, c) for w, c in winner_counts.items() if c >= 2]
    if dominant_winners and len(metrics_list) >= 4:
        for winner, count in dominant_winners:
            win_rate = count / len(metrics_list)
            if win_rate >= 0.5:
                patterns.append({
                    "type": "dominant_winner",
                    "player": winner,
                    "wins": count,
                    "total": len(metrics_list),
                    "description": f"{winner} won {count}/{len(metrics_list)} competitions ({win_rate:.0%})"
                })
    
    return patterns
