import streamlit as st


def render_sidebar_filters(df):
    st.sidebar.markdown(
        """
        <div class="sb-title-box">
            <div class="sb-title">Dashboard Filters</div>
            <div class="sb-sub">Filter by geography, state, date, and load</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.markdown('<div class="sb-group-label">1. Region &amp; State</div>', unsafe_allow_html=True)

    geographies = sorted(df["geography_type"].dropna().unique().tolist())
    selected_geographies = st.sidebar.multiselect(
        "Geography Type",
        options=geographies,
        default=geographies,
        key="f_geo"
    )

    geo_df_sub = df[df["geography_type"].isin(selected_geographies)]
    available_states = sorted(geo_df_sub["state_name"].dropna().unique().tolist())

    scope_mode = st.sidebar.radio(
        "State Selection",
        options=["All States", "Top 10 States", "Custom"],
        horizontal=True,
        key="f_scope"
    )

    if scope_mode == "All States":
        selected_states = available_states
    elif scope_mode == "Top 10 States":
        selected_states = (
            geo_df_sub[geo_df_sub["state_name"].str.lower() != "all india"]
            .groupby("state_name")["demand_mw"]
            .mean()
            .nlargest(10)
            .index.tolist()
        )
    else:
        default_pick = available_states[:5] if len(available_states) >= 5 else available_states
        selected_states = st.sidebar.multiselect(
            "Select States",
            options=available_states,
            default=default_pick,
            key="f_custom_states"
        )

    st.sidebar.markdown('<div class="sb-group-label">2. Date Range</div>', unsafe_allow_html=True)

    min_date = df["analysis_date"].min().date()
    max_date = df["analysis_date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Analysis Period",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="f_dates"
    )

    st.sidebar.markdown('<div class="sb-group-label">3. Demand Range (MW)</div>', unsafe_allow_html=True)

    min_mw = float(df["demand_mw"].min())
    max_mw = float(df["demand_mw"].max())

    if min_mw < max_mw:
        selected_demand = st.sidebar.slider(
            "Demand Filter",
            min_value=min_mw,
            max_value=max_mw,
            value=(min_mw, max_mw),
            format="%.0f MW",
            key="f_demand"
        )
    else:
        selected_demand = (min_mw, max_mw)

    filtered_df = df[
        (df["state_name"].isin(selected_states)) &
        (df["geography_type"].isin(selected_geographies)) &
        (df["demand_mw"].between(selected_demand[0], selected_demand[1]))
    ].copy()

    if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
        start_d, end_d = selected_dates
        filtered_df = filtered_df[
            filtered_df["analysis_date"].dt.date.between(start_d, end_d)
        ].copy()
    elif selected_dates and not isinstance(selected_dates, (tuple, list)):
        filtered_df = filtered_df[
            filtered_df["analysis_date"].dt.date == selected_dates
        ].copy()

    if filtered_df.empty:
        st.warning("No records match your selected filters. Click Reset Filters in the sidebar.")
        st.stop()

    st.sidebar.markdown(
        f"""
        <div class="sb-meta-card">
            <strong>Active States:</strong> {len(selected_states)}<br>
            <strong>Total Records:</strong> {len(filtered_df):,}<br>
            <strong>Period:</strong> {min_date.strftime('%d %b %Y')} – {max_date.strftime('%d %b %Y')}
        </div>
        """,
        unsafe_allow_html=True
    )

    c_ref, c_rst = st.sidebar.columns(2, gap="small")
    with c_ref:
        if st.button("↻ Refresh Data", use_container_width=True):
            st.rerun()
    with c_rst:
        if st.button("↺ Reset Filters", use_container_width=True):
            for k in ["f_geo", "f_scope", "f_custom_states", "f_dates", "f_demand"]:
                if k in st.session_state:
                    del st.session_state[k]
            st.rerun()

    return filtered_df