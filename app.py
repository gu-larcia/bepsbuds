"""BepsBuds v2.0.0

Fatigue & Engagement Insights for OSRS Clans.
Analyze competition patterns and benchmark against other groups.
"""

import streamlit as st
from typing import Dict, List, Optional

from config import (
    APP_TITLE, APP_ICON, APP_VERSION, APP_SUBTITLE,
    WOM_API_BASE, WOM_USER_AGENT,
    DEFAULT_GROUP_ID, BENCHMARK_GROUPS,
    CACHE_TTL_GROUP, CACHE_TTL_COMPETITIONS, CACHE_TTL_COMPETITION,
)
from services import WOMClient, parse_wom_datetime
from analysis import (
    analyze_competition_sequence,
    calculate_aggregate_stats,
    CompetitionMetrics,
)
from ui import (
    MODERN_CSS,
    render_api_status,
    render_empty_state,
    render_overview_page,
    render_browser_page,
    render_fatigue_page,
    render_dynamics_page,
    render_comparison_page,
)


# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(MODERN_CSS, unsafe_allow_html=True)


# ===== Cached API Functions =====

@st.cache_resource
def get_api_client() -> WOMClient:
    """Get singleton API client with optional API key from secrets."""
    api_key = None
    
    try:
        api_key = st.secrets.get("WOM_API_KEY", None)
    except Exception:
        pass
    
    return WOMClient(
        base_url=WOM_API_BASE,
        api_key=api_key,
        user_agent=WOM_USER_AGENT
    )


@st.cache_data(ttl=CACHE_TTL_GROUP, show_spinner=False)
def fetch_group(_client: WOMClient, group_id: int) -> Optional[Dict]:
    """Fetch group details."""
    try:
        return _client.get_group(group_id)
    except Exception as e:
        st.error(f"Failed to fetch group {group_id}: {e}")
        return None


@st.cache_data(ttl=CACHE_TTL_COMPETITIONS, show_spinner=False)
def fetch_competitions(_client: WOMClient, group_id: int) -> List[Dict]:
    """Fetch all competitions for a group."""
    try:
        return _client.get_group_competitions(group_id)
    except Exception as e:
        st.error(f"Failed to fetch competitions: {e}")
        return []


@st.cache_data(ttl=CACHE_TTL_COMPETITION, show_spinner=False)
def fetch_competition_details(_client: WOMClient, competition_id: int) -> Optional[Dict]:
    """Fetch full competition details with participations."""
    try:
        return _client.get_competition(competition_id)
    except Exception as e:
        st.warning(f"Failed to fetch competition {competition_id}: {e}")
        return None


def load_full_competition_data(client: WOMClient, competitions: List[Dict]) -> List[Dict]:
    """Load full details for all competitions."""
    full_data = []
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i, comp in enumerate(competitions):
        status_text.text(f"Loading competition {i+1}/{len(competitions)}: {comp.get('title', 'Unknown')[:30]}...")
        progress_bar.progress((i + 1) / len(competitions))
        
        details = fetch_competition_details(client, comp["id"])
        if details:
            full_data.append(details)
    
    progress_bar.empty()
    status_text.empty()
    
    return full_data


def main():
    """Main application."""
    
    # Initialize session state
    if "primary_group_id" not in st.session_state:
        st.session_state.primary_group_id = DEFAULT_GROUP_ID
    if "benchmark_group_id" not in st.session_state:
        st.session_state.benchmark_group_id = None
    if "groups_data" not in st.session_state:
        st.session_state.groups_data = {}
    if "groups_metrics" not in st.session_state:
        st.session_state.groups_metrics = {}
    
    # Header
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title(f"{APP_ICON} {APP_TITLE}")
        st.caption(f"v{APP_VERSION} • {APP_SUBTITLE}")
    
    # Initialize client
    client = get_api_client()
    rate_info = client.get_rate_limit_status()
    
    with col2:
        st.markdown(
            render_api_status(rate_info["has_api_key"], rate_info["rate_limit"]),
            unsafe_allow_html=True
        )
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Primary group input
        st.subheader("Primary Group")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            group_id_input = st.number_input(
                "Group ID",
                min_value=1,
                value=st.session_state.primary_group_id,
                help="Enter any WiseOldMan group ID"
            )
        with col2:
            st.write("")  # Spacing
            st.write("")
            load_primary = st.button("Load", key="load_primary", use_container_width=True)
        
        if load_primary or st.session_state.primary_group_id != group_id_input:
            st.session_state.primary_group_id = group_id_input
        
        st.divider()
        
        # Benchmark group selector
        st.subheader("Benchmark Group")
        
        benchmark_options = {"None": None}
        for key, info in BENCHMARK_GROUPS.items():
            benchmark_options[f"{info['name']} ({info['id']})"] = info["id"]
        benchmark_options["Custom ID..."] = -1
        
        selected_benchmark = st.selectbox(
            "Select benchmark",
            options=list(benchmark_options.keys()),
            index=0,
        )
        
        benchmark_id = benchmark_options[selected_benchmark]
        
        if benchmark_id == -1:
            custom_benchmark = st.number_input(
                "Custom Benchmark ID",
                min_value=1,
                value=BENCHMARK_GROUPS["elevated"]["id"]
            )
            benchmark_id = custom_benchmark
        
        if st.button("Load Benchmark", use_container_width=True) and benchmark_id:
            st.session_state.benchmark_group_id = benchmark_id
        
        st.divider()
        
        # Refresh button
        if st.button("🔄 Refresh All Data", use_container_width=True):
            st.cache_data.clear()
            st.session_state.groups_data = {}
            st.session_state.groups_metrics = {}
            st.toast("Cache cleared!")
            st.rerun()
        
        st.divider()
        
        # Quick links
        st.subheader("🔗 Quick Links")
        st.link_button(
            "WiseOldMan",
            "https://wiseoldman.net",
            use_container_width=True
        )
        st.link_button(
            "WOM API Docs",
            "https://docs.wiseoldman.net",
            use_container_width=True
        )
    
    # Load primary group data
    with st.spinner("Loading group data..."):
        primary_group = fetch_group(client, st.session_state.primary_group_id)
    
    if not primary_group:
        st.markdown(
            render_empty_state(
                "Group Not Found",
                f"Could not load group with ID {st.session_state.primary_group_id}. Check the ID and try again.",
                "❌"
            ),
            unsafe_allow_html=True
        )
        return
    
    # Store group info
    primary_name = primary_group.get("name", f"Group {st.session_state.primary_group_id}")
    st.session_state.groups_data[primary_name] = primary_group
    
    # Load competitions
    with st.spinner("Loading competitions..."):
        competitions = fetch_competitions(client, st.session_state.primary_group_id)
    
    if not competitions:
        st.markdown(
            render_empty_state(
                "No Competitions Found",
                f"{primary_name} has no recorded competitions.",
                "📭"
            ),
            unsafe_allow_html=True
        )
        return
    
    # Load full competition data
    with st.spinner("Loading competition details..."):
        full_competitions = load_full_competition_data(client, competitions)
    
    # Analyze competitions
    member_count = primary_group.get("memberCount", 100)
    primary_metrics = analyze_competition_sequence(full_competitions, member_count)
    st.session_state.groups_metrics[primary_name] = primary_metrics
    
    # Load benchmark if selected
    benchmark_metrics = None
    benchmark_name = None
    
    if st.session_state.benchmark_group_id:
        with st.spinner("Loading benchmark data..."):
            benchmark_group = fetch_group(client, st.session_state.benchmark_group_id)
            
            if benchmark_group:
                benchmark_name = benchmark_group.get("name", f"Group {st.session_state.benchmark_group_id}")
                st.session_state.groups_data[benchmark_name] = benchmark_group
                
                benchmark_comps = fetch_competitions(client, st.session_state.benchmark_group_id)
                
                if benchmark_comps:
                    # For large benchmark groups, limit to most recent 100 competitions
                    if len(benchmark_comps) > 100:
                        st.info(f"Benchmark has {len(benchmark_comps)} competitions. Loading most recent 100.")
                        benchmark_comps = sorted(
                            benchmark_comps,
                            key=lambda c: parse_wom_datetime(c.get("endsAt")) or "",
                            reverse=True
                        )[:100]
                    
                    full_benchmark_comps = load_full_competition_data(client, benchmark_comps)
                    benchmark_member_count = benchmark_group.get("memberCount", 100)
                    benchmark_metrics = analyze_competition_sequence(full_benchmark_comps, benchmark_member_count)
                    st.session_state.groups_metrics[benchmark_name] = benchmark_metrics
    
    # Calculate aggregate stats
    aggregate_stats = calculate_aggregate_stats(primary_metrics)
    
    # Main content - Tabs
    tabs = st.tabs([
        "📊 Overview",
        "📋 Browser",
        "😴 Fatigue Analysis",
        "⚔️ Dynamics",
        "🔄 Comparison",
    ])
    
    # Tab 1: Overview
    with tabs[0]:
        render_overview_page(primary_group, primary_metrics, aggregate_stats)
    
    # Tab 2: Competition Browser
    with tabs[1]:
        render_browser_page(primary_metrics, full_competitions)
    
    # Tab 3: Fatigue Analysis
    with tabs[2]:
        render_fatigue_page(
            primary_name,
            primary_metrics,
            benchmark_metrics,
            benchmark_name or "Benchmark"
        )
    
    # Tab 4: Competition Dynamics
    with tabs[3]:
        render_dynamics_page(primary_metrics)
    
    # Tab 5: Cross-Group Comparison
    with tabs[4]:
        render_comparison_page(
            st.session_state.groups_data,
            st.session_state.groups_metrics
        )


if __name__ == "__main__":
    main()
