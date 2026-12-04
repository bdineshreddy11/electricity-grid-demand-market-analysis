
import streamlit as st
import pandas as pd

from config import PAGE_TITLE, PAGE_ICON, BACKGROUND_IMAGE_PATH
from database import create_connection

from analysis import (
    prepare_data,
    get_latest_kpis,
    get_state_analysis,
    get_trend_analysis,
    get_demand_comparison,
    get_top_states,
    get_bottom_states,
    get_utilization_analysis,
    get_frequency_trend,
    get_monthly_analysis
)

from ui_components import (
    load_css,
    apply_local_background,
    render_header_and_kpis,
    render_footer
)

from filters import render_sidebar_filters

from charts import (
    render_trend_tab,
    render_state_tab,
    render_peak_tab,
    render_frequency_tab
)

# ==========================================================
# 1. PAGE SETUP
# ==========================================================

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css("styles.css")
apply_local_background(BACKGROUND_IMAGE_PATH)

if "selected_tab" not in st.session_state:
    st.session_state.selected_tab = "Trend"

# ==========================================================
# 2. FETCH ELECTRICITY DATA FROM MYSQL
# ==========================================================

@st.cache_data(ttl=300, show_spinner=False)
def fetch_electricity_data():

    query = """
        SELECT
            f.source_row_id,
            s.state_name,
            s.geography_type,
            d.full_date,
            d.year,
            d.quarter,
            d.month_number,
            d.month_name,
            d.day_name,
            f.collected_at,
            f.observation_timestamp,
            f.demand_mw,
            f.peak_mw,
            f.frequency_hz

        FROM factelectricitydemand f

        INNER JOIN dimstate s
            ON f.state_key = s.state_key

        INNER JOIN dimdate d
            ON f.date_key = d.date_key

        ORDER BY f.observation_timestamp
    """

    connection = None

    try:

        connection = create_connection()

        if connection is None:
            return None, "Unable to connect to MySQL database."

        raw_df = pd.read_sql(query, connection)

        if raw_df.empty:
            return raw_df, "Database connected, but no electricity records were found."

        return raw_df, None

    except Exception as error:

        return None, f"Database query failed: {error}"

    finally:

        if connection is not None:
            connection.close()

# ==========================================================
# 3. LOAD DATA
# ==========================================================

with st.spinner("Loading electricity demand records..."):

    raw_df, database_error = fetch_electricity_data()

if database_error:

    st.error(database_error)

    st.info(
        "Please check your MySQL server, database credentials, "
        "network access and database tables."
    )

    st.stop()

if raw_df is None or raw_df.empty:

    st.warning("No electricity records available.")

    st.stop()

# ==========================================================
# 4. DATA PREPARATION
# ==========================================================

try:

    df = prepare_data(raw_df)

except Exception as error:

    st.error(f"Data preparation failed: {error}")
    st.stop()

if df.empty:

    st.warning("No valid electricity demand records available.")

    st.stop()

# ==========================================================
# 5. SIDEBAR FILTERS
# ==========================================================

filtered_df = render_sidebar_filters(df)

state_only_df = filtered_df[
    filtered_df["state_name"].str.strip().str.lower() != "all india"
].copy()

if state_only_df.empty:
    state_only_df = filtered_df.copy()

# ==========================================================
# 6. CALCULATE DASHBOARD METRICS
# ==========================================================

kpis = get_latest_kpis(filtered_df)

state_analysis = get_state_analysis(filtered_df)

trend_data = get_trend_analysis(filtered_df)

monthly_data = get_monthly_analysis(filtered_df)

comparison = get_demand_comparison(filtered_df)

top_states = get_top_states(state_analysis)

bottom_states = get_bottom_states(state_analysis)

utilization_df = get_utilization_analysis(state_analysis)

freq_trend_df = get_frequency_trend(filtered_df)

top_state_name = (
    state_analysis.iloc[0]["state_name"]
    if not state_analysis.empty
    else "N/A"
)

top_state_mw = (
    float(state_analysis.iloc[0]["average_demand"])
    if not state_analysis.empty
    else 0.0
)

# ==========================================================
# 7. DASHBOARD HEADER AND KPIs
# ==========================================================

render_header_and_kpis(
    kpis=kpis,
    top_state_name=top_state_name,
    top_state_mw=top_state_mw
)

# ==========================================================
# 8. FOUR-BUTTON DASHBOARD NAVIGATION
# ==========================================================

nav_cols = st.columns(4, gap="small")

tabs = [
    ("Trend", "📈 1. Demand Trend Analysis"),
    ("State", "🗺️ 2. State Performance Analysis"),
    ("Peak", "⚡ 3. Peak Demand Analysis"),
    ("SourceFreq", "〰️ 4. Frequency & Data Quality")
]

for col, (t_key, t_label) in zip(nav_cols, tabs):

    with col:

        if st.button(
            t_label,
            key=f"tab_{t_key}",
            type=(
                "primary"
                if st.session_state.selected_tab == t_key
                else "secondary"
            ),
            use_container_width=True
        ):

            st.session_state.selected_tab = t_key
            st.rerun()

# ==========================================================
# 9. RENDER SELECTED DASHBOARD
# ==========================================================

tab = st.session_state.selected_tab

if tab == "Trend":

    render_trend_tab(
        state_only_df,
        trend_data,
        monthly_data
    )

elif tab == "State":

    render_state_tab(
        state_only_df,
        state_analysis,
        top_states,
        bottom_states
    )

elif tab == "Peak":

    render_peak_tab(
        state_only_df,
        state_analysis,
        comparison,
        utilization_df
    )

elif tab == "SourceFreq":

    render_frequency_tab(
        filtered_df,
        state_only_df,
        state_analysis,
        freq_trend_df
    )

# ==========================================================
# 10. UNDERLYING RECORDS AND CSV DOWNLOAD
# ==========================================================

with st.expander(
    "View Underlying Records & Download CSV",
    expanded=False
):

    cols = [
        "state_name",
        "geography_type",
        "full_date",
        "observation_timestamp",
        "demand_mw",
        "peak_mw",
        "frequency_hz"
    ]

    st.dataframe(
        filtered_df.sort_values(
            by="analysis_date",
            ascending=False
        )[cols],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="⬇ Download Filtered Data (CSV)",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="electricity_grid_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )

# ==========================================================
# 11. FOOTER
# ==========================================================

render_footer()