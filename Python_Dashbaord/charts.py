import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from config import INDIA_STATE_COORDS
from layout_helpers import format_chart
from ui_components import render_section_bar


# =========================================================
# TAB 1: DEMAND TREND (6 CHARTS)
# =========================================================

def render_trend_tab(state_only_df, trend_data, monthly_data):
    render_section_bar(
        "1. Electricity Demand Trend Analysis",
        "Temporal demand fluctuations across dates, months, weekdays vs. weekends, and rolling averages"
    )

    r1_c1, r1_c2 = st.columns(2, gap="small")
    with r1_c1:
        if not trend_data.empty:
            fig_t1 = go.Figure()
            fig_t1.add_trace(go.Scatter(
                x=trend_data["analysis_date"],
                y=trend_data["maximum_state_demand"],
                name="Peak State Demand (MW)",
                mode="lines+markers",
                line=dict(color="#d97706", width=2, dash="dot"),
                marker=dict(size=5, color="#d97706")
            ))
            fig_t1.add_trace(go.Scatter(
                x=trend_data["analysis_date"],
                y=trend_data["average_demand"],
                name="Average State Demand (MW)",
                mode="lines+markers",
                line=dict(color="#1d4ed8", width=2.5),
                marker=dict(size=6, color="#1d4ed8"),
                fill="tozeroy",
                fillcolor="rgba(29, 78, 216, 0.08)"
            ))
            fig_t1.update_layout(hovermode="x unified")
            st.plotly_chart(format_chart(fig_t1, "1. Daily Electricity Demand vs. Peak State Trend (MW)"), use_container_width=True)

    with r1_c2:
        if not monthly_data.empty:
            fig_t2 = px.area(
                monthly_data,
                x="month",
                y=["average_demand", "average_peak"],
                markers=True,
                color_discrete_map={"average_demand": "#1d4ed8", "average_peak": "#d97706"}
            )
            st.plotly_chart(format_chart(fig_t2, "2. Monthly Average Demand vs. Peak Demand Trend (MW)"), use_container_width=True)

    r2_c1, r2_c2 = st.columns(2, gap="small")
    with r2_c1:
        if "day_name" in state_only_df.columns and not state_only_df["day_name"].dropna().empty:
            day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            dow_df = state_only_df.groupby("day_name", as_index=False).agg(avg_demand=("demand_mw", "mean"))
            dow_df["day_name"] = pd.Categorical(dow_df["day_name"], categories=day_order, ordered=True)
            dow_df = dow_df.sort_values("day_name").dropna()

            fig_t3 = px.bar(dow_df, x="day_name", y="avg_demand", text="avg_demand", color_discrete_sequence=["#0f2942"])
            fig_t3.update_traces(texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
            fig_t3.update_layout(xaxis_title="", yaxis_title="Average Demand (MW)")
            st.plotly_chart(format_chart(fig_t3, "3. Day-wise Average Demand Pattern (MW)"), use_container_width=True)

    with r2_c2:
        if "day_name" in state_only_df.columns and not state_only_df["day_name"].dropna().empty:
            wk_df = state_only_df.copy()
            wk_df["Day_Category"] = wk_df["day_name"].apply(
                lambda d: "Weekend" if str(d) in ["Saturday", "Sunday"] else "Weekday"
            )
            wk_summary = wk_df.groupby("Day_Category", as_index=False).agg(
                avg_demand=("demand_mw", "mean"), avg_peak=("peak_mw", "mean")
            )
            fig_t4 = px.bar(
                wk_summary,
                x="Day_Category",
                y=["avg_demand", "avg_peak"],
                barmode="group",
                text_auto=".0f",
                color_discrete_map={"avg_demand": "#0d9488", "avg_peak": "#d97706"}
            )
            fig_t4.update_layout(xaxis_title="", yaxis_title="Demand (MW)")
            st.plotly_chart(format_chart(fig_t4, "4. Weekday vs. Weekend Load Profile (MW)"), use_container_width=True)

    r3_c1, r3_c2 = st.columns(2, gap="small")
    with r3_c1:
        if not trend_data.empty:
            fig_t5 = go.Figure()
            fig_t5.add_trace(go.Scatter(x=trend_data["analysis_date"], y=trend_data["maximum_state_demand"], name="Max State Demand", line=dict(color="#dc2626", width=2)))
            fig_t5.add_trace(go.Scatter(x=trend_data["analysis_date"], y=trend_data["minimum_state_demand"], name="Min State Demand", line=dict(color="#0d9488", width=2), fill="tonexty", fillcolor="rgba(13, 148, 136, 0.12)"))
            st.plotly_chart(format_chart(fig_t5, "5. Daily Regional Demand Spread: Max vs. Min State (MW)"), use_container_width=True)

    with r3_c2:
        if not trend_data.empty:
            roll_df = trend_data.sort_values("analysis_date").copy()
            roll_df["rolling_7d"] = roll_df["average_demand"].rolling(window=7, min_periods=1).mean()
            fig_t6 = go.Figure()
            fig_t6.add_trace(go.Bar(x=roll_df["analysis_date"], y=roll_df["average_demand"], name="Daily Avg (MW)", marker_color="rgba(147, 197, 253, 0.7)"))
            fig_t6.add_trace(go.Scatter(x=roll_df["analysis_date"], y=roll_df["rolling_7d"], name="7-Day Moving Avg (MW)", line=dict(color="#0f2942", width=3)))
            st.plotly_chart(format_chart(fig_t6, "6. Smoothed 7-Day Rolling Demand Trajectory (MW)"), use_container_width=True)


# =========================================================
# TAB 2: STATE PERFORMANCE & INDIA MAP (6 CHARTS)
# =========================================================

def render_state_tab(state_only_df, state_analysis, top_states, bottom_states):
    render_section_bar(
        "2. State-wise Demand Performance & Geospatial Map",
        "Geographic demand distribution across India, state rankings, and Pareto concentration"
    )

    r1_c1, r1_c2 = st.columns(2, gap="small")
    with r1_c1:
        if not state_analysis.empty:
            map_df = state_analysis.copy()
            map_df["lat"] = map_df["state_name"].map(lambda s: INDIA_STATE_COORDS.get(s, (None, None))[0])
            map_df["lon"] = map_df["state_name"].map(lambda s: INDIA_STATE_COORDS.get(s, (None, None))[1])
            map_df = map_df.dropna(subset=["lat", "lon"])

            if not map_df.empty:
                fig_s1 = px.scatter_geo(
                    map_df,
                    lat="lat",
                    lon="lon",
                    size="average_demand",
                    color="average_demand",
                    hover_name="state_name",
                    hover_data={"average_demand": ":,.0f", "maximum_demand": ":,.0f", "lat": False, "lon": False},
                    color_continuous_scale=["#38bdf8", "#1d4ed8", "#0f2942"],
                    size_max=32
                )
                fig_s1.update_geos(
                    scope="asia",
                    center=dict(lat=22.5, lon=82.5),
                    projection_scale=4.2,
                    showcountries=True,
                    countrycolor="#cbd5e1",
                    showland=True,
                    landcolor="#f8fafc",
                    showocean=True,
                    oceancolor="#eff6ff"
                )
                fig_s1.update_layout(coloraxis_showscale=False)
                st.plotly_chart(format_chart(fig_s1, "1. India State-wise Electricity Demand Map (MW)", height=365), use_container_width=True)

    with r1_c2:
        if not state_analysis.empty:
            fig_s2 = px.bar(
                state_analysis,
                x="state_name",
                y="average_demand",
                color="average_demand",
                color_continuous_scale=["#93c5fd", "#1d4ed8", "#0f2942"],
                labels={"state_name": "State / Region", "average_demand": "Average Demand (MW)"}
            )
            fig_s2.update_layout(coloraxis_showscale=False, xaxis_tickangle=-40)
            st.plotly_chart(format_chart(fig_s2, "2. State-wise Average Demand Across All Regions (MW)", height=365), use_container_width=True)

    r2_c1, r2_c2 = st.columns(2, gap="small")
    with r2_c1:
        if not top_states.empty:
            fig_s3 = px.bar(top_states, x="average_demand", y="state_name", orientation="h", text="average_demand", color_discrete_sequence=["#1d4ed8"])
            fig_s3.update_traces(texttemplate="%{text:,.0f} MW", textposition="outside", cliponaxis=False)
            fig_s3.update_layout(yaxis={"categoryorder": "total ascending", "title": ""}, xaxis={"title": ""})
            st.plotly_chart(format_chart(fig_s3, "3. Top 10 Highest-Demand States (MW)"), use_container_width=True)

    with r2_c2:
        if not bottom_states.empty:
            fig_s4 = px.bar(bottom_states, x="average_demand", y="state_name", orientation="h", text="average_demand", color_discrete_sequence=["#0d9488"])
            fig_s4.update_traces(texttemplate="%{text:,.0f} MW", textposition="outside", cliponaxis=False)
            fig_s4.update_layout(yaxis={"categoryorder": "total ascending", "title": ""}, xaxis={"title": ""})
            st.plotly_chart(format_chart(fig_s4, "4. Lowest-Demand Regions / UTs (MW)"), use_container_width=True)

    r3_c1, r3_c2 = st.columns(2, gap="small")
    with r3_c1:
        geo_share = state_only_df.groupby("geography_type", as_index=False).agg(total_demand=("demand_mw", "sum"))
        if not geo_share.empty:
            fig_s5 = px.pie(geo_share, names="geography_type", values="total_demand", hole=0.52, color_discrete_sequence=["#0f2942", "#1d4ed8", "#0d9488", "#d97706"])
            fig_s5.update_traces(textinfo="percent+label", textfont_size=11)
            st.plotly_chart(format_chart(fig_s5, "5. Regional Load Share by Geography Type"), use_container_width=True)

    with r3_c2:
        if not state_analysis.empty:
            pareto_df = state_analysis.head(12).copy()
            total_mw_sum = state_analysis["average_demand"].sum()
            pareto_df["cum_pct"] = (pareto_df["average_demand"].cumsum() / total_mw_sum) * 100

            fig_s6 = go.Figure()
            fig_s6.add_trace(go.Bar(x=pareto_df["state_name"], y=pareto_df["average_demand"], name="Avg Demand (MW)", marker_color="#0f2942"))
            fig_s6.add_trace(go.Scatter(x=pareto_df["state_name"], y=pareto_df["cum_pct"], name="Cumulative Share (%)", yaxis="y2", mode="lines+markers", line=dict(color="#d97706", width=2.5)))
            fig_s6.update_layout(yaxis2=dict(overlaying="y", side="right", range=[0, 105], showgrid=False, ticksuffix="%"), xaxis_tickangle=-35)
            st.plotly_chart(format_chart(fig_s6, "6. Pareto Load Concentration Curve (Top 12 States)"), use_container_width=True)


# =========================================================
# TAB 3: PEAK DEMAND ANALYSIS (6 CHARTS)
# =========================================================

def render_peak_tab(state_only_df, state_analysis, comparison, utilization_df):
    render_section_bar(
        "3. Peak Demand & Capacity Utilization Analysis",
        "Actual vs. peak demand comparison, utilization stress levels, reserve headroom, and daily peak trends"
    )

    r1_c1, r1_c2 = st.columns(2, gap="small")
    with r1_c1:
        if not comparison.empty:
            top_comp_states = state_analysis.head(10)["state_name"].tolist()
            comp_subset = comparison[comparison["state_name"].isin(top_comp_states)]
            fig_p1 = px.bar(
                comp_subset,
                x="state_name",
                y="Demand (MW)",
                color="Demand Type",
                barmode="group",
                color_discrete_map={"Actual Demand": "#0d9488", "Peak Demand": "#d97706"},
                labels={"state_name": "State"}
            )
            fig_p1.update_layout(xaxis_tickangle=-35)
            st.plotly_chart(format_chart(fig_p1, "1. Actual Demand vs. Peak Demand (Top 10 States)"), use_container_width=True)

    with r1_c2:
        if not utilization_df.empty:
            util_top = utilization_df.head(10).sort_values("peak_utilization", ascending=True)
            fig_p2 = px.bar(
                util_top,
                x="peak_utilization",
                y="state_name",
                orientation="h",
                text="peak_utilization",
                color="peak_utilization",
                color_continuous_scale=["#0d9488", "#d97706", "#dc2626"]
            )
            fig_p2.update_traces(texttemplate="%{text:.1f}%", textposition="outside", cliponaxis=False)
            fig_p2.update_layout(coloraxis_showscale=False, yaxis={"title": ""}, xaxis={"title": "Utilization (%)", "range": [0, 108]})
            st.plotly_chart(format_chart(fig_p2, "2. Peak Capacity Utilization Rate (%) by State"), use_container_width=True)

    r2_c1, r2_c2 = st.columns(2, gap="small")
    with r2_c1:
        if not state_analysis.empty:
            hr_df = state_analysis.head(10).copy()
            fig_p3 = go.Figure()
            fig_p3.add_trace(go.Bar(x=hr_df["state_name"], y=hr_df["average_demand"], name="Actual Demand (MW)", marker_color="#1d4ed8"))
            fig_p3.add_trace(go.Bar(x=hr_df["state_name"], y=hr_df["headroom_mw"].clip(lower=0), name="Reserve Headroom (MW)", marker_color="#cbd5e1"))
            fig_p3.update_layout(barmode="stack", xaxis_tickangle=-35)
            st.plotly_chart(format_chart(fig_p3, "3. Actual Load vs. Reserve Peak Headroom (Top 10 States)"), use_container_width=True)

    with r2_c2:
        if not utilization_df.empty:
            risk_df = utilization_df.copy()
            risk_df["Risk_Tier"] = risk_df["peak_utilization"].apply(
                lambda x: "Critical (>90%)" if x >= 90 else ("Moderate (75–90%)" if x >= 75 else "Healthy (<75%)")
            )
            risk_counts = risk_df["Risk_Tier"].value_counts().reset_index()
            risk_counts.columns = ["Risk_Tier", "State_Count"]

            fig_p4 = px.pie(
                risk_counts,
                names="Risk_Tier",
                values="State_Count",
                hole=0.5,
                color="Risk_Tier",
                color_discrete_map={"Critical (>90%)": "#dc2626", "Moderate (75–90%)": "#d97706", "Healthy (<75%)": "#0d9488"}
            )
            fig_p4.update_traces(textinfo="value+percent+label")
            st.plotly_chart(format_chart(fig_p4, "4. State Grid Stress Risk Classification"), use_container_width=True)

    r3_c1, r3_c2 = st.columns(2, gap="small")
    with r3_c1:
        daily_util = (
            state_only_df.dropna(subset=["peak_mw"])
            .groupby(pd.Grouper(key="analysis_date", freq="D"))
            .agg(demand=("demand_mw", "mean"), peak=("peak_mw", "mean"))
            .reset_index()
        )
        daily_util = daily_util[daily_util["peak"] > 0]
        if not daily_util.empty:
            daily_util["util_pct"] = (daily_util["demand"] / daily_util["peak"]) * 100
            fig_p5 = px.line(daily_util, x="analysis_date", y="util_pct", markers=True, color_discrete_sequence=["#d97706"])
            fig_p5.update_layout(xaxis_title="Date", yaxis_title="Utilization (%)")
            st.plotly_chart(format_chart(fig_p5, "5. Daily System Peak Utilization Trend (%)"), use_container_width=True)

    with r3_c2:
        if not state_analysis.empty:
            scat_p = state_analysis.dropna(subset=["average_peak"])
            fig_p6 = px.scatter(
                scat_p,
                x="average_demand",
                y="average_peak",
                size="maximum_demand",
                color="peak_utilization",
                hover_name="state_name",
                color_continuous_scale=["#0d9488", "#d97706", "#dc2626"],
                labels={"average_demand": "Actual Avg Demand (MW)", "average_peak": "Average Peak (MW)"}
            )
            fig_p6.update_layout(coloraxis_showscale=False)
            st.plotly_chart(format_chart(fig_p6, "6. Actual Demand vs. Peak Capacity Correlation"), use_container_width=True)


# =========================================================
# TAB 4: FREQUENCY & DATA QUALITY (6 CHARTS)
# =========================================================

def render_frequency_tab(filtered_df, state_only_df, state_analysis, freq_trend_df):
    render_section_bar(
        "4. Grid Frequency Stability (50.00 Hz) & Data Quality Audit",
        "IEGC statutory compliance (49.90–50.05 Hz), frequency deviations, and pipeline completeness"
    )

    r1_c1, r1_c2 = st.columns(2, gap="small")
    with r1_c1:
        if not freq_trend_df.empty:
            fig_f1 = px.line(
                freq_trend_df,
                x="analysis_date",
                y="average_frequency",
                markers=True,
                color_discrete_sequence=["#4f46e5"],
                labels={"analysis_date": "Date", "average_frequency": "Frequency (Hz)"}
            )
            fig_f1.add_hrect(y0=49.90, y1=50.05, fillcolor="rgba(13, 148, 136, 0.12)", line_width=0, annotation_text="IEGC Normal Band (49.90–50.05 Hz)", annotation_position="top left")
            fig_f1.add_hline(y=50.00, line_dash="dash", line_color="#0d9488")
            st.plotly_chart(format_chart(fig_f1, "1. Daily Average Grid Frequency Stability (Hz)"), use_container_width=True)
        else:
            st.info("No grid frequency readings available for the selected filters.")

    with r1_c2:
        freq_state_df = (
            state_only_df.dropna(subset=["frequency_hz"])
            .groupby("state_name", as_index=False)
            .agg(avg_demand=("demand_mw", "mean"), avg_freq=("frequency_hz", "mean"))
        )
        if not freq_state_df.empty:
            fig_f2 = px.scatter(
                freq_state_df,
                x="avg_demand",
                y="avg_freq",
                size="avg_demand",
                color="avg_freq",
                hover_name="state_name",
                color_continuous_scale=["#d97706", "#0d9488", "#1d4ed8"],
                labels={"avg_demand": "Average Demand (MW)", "avg_freq": "Average Frequency (Hz)"}
            )
            fig_f2.add_hline(y=50.00, line_dash="dash", line_color="#0f2942")
            fig_f2.update_layout(coloraxis_showscale=False)
            st.plotly_chart(format_chart(fig_f2, "2. Demand (MW) vs. Grid Frequency (Hz) by State"), use_container_width=True)

    r2_c1, r2_c2 = st.columns(2, gap="small")
    with r2_c1:
        freq_vals = state_only_df.dropna(subset=["frequency_hz"])
        if not freq_vals.empty:
            fig_f3 = px.histogram(freq_vals, x="frequency_hz", nbins=25, color_discrete_sequence=["#4f46e5"], labels={"frequency_hz": "Frequency (Hz)"})
            fig_f3.add_vline(x=50.00, line_dash="dash", line_color="#0d9488")
            st.plotly_chart(format_chart(fig_f3, "3. Grid Frequency Distribution Histogram (Hz)"), use_container_width=True)

    with r2_c2:
        freq_dev_df = (
            state_only_df.dropna(subset=["frequency_hz"])
            .groupby("state_name", as_index=False)
            .agg(avg_freq=("frequency_hz", "mean"))
        )
        if not freq_dev_df.empty:
            freq_dev_df["deviation_hz"] = freq_dev_df["avg_freq"] - 50.00
            freq_dev_df = freq_dev_df.sort_values("deviation_hz").head(12)
            fig_f4 = px.bar(
                freq_dev_df,
                x="deviation_hz",
                y="state_name",
                orientation="h",
                color="deviation_hz",
                color_continuous_scale=["#dc2626", "#0d9488", "#1d4ed8"],
                labels={"deviation_hz": "Deviation from 50.00 Hz", "state_name": ""}
            )
            fig_f4.update_layout(coloraxis_showscale=False)
            st.plotly_chart(format_chart(fig_f4, "4. State Frequency Deviation from 50.00 Hz Nominal"), use_container_width=True)

    r3_c1, r3_c2 = st.columns(2, gap="small")
    with r3_c1:
        rec_by_state = state_analysis.head(12).sort_values("record_count", ascending=True)
        if not rec_by_state.empty:
            fig_f5 = px.bar(rec_by_state, x="record_count", y="state_name", orientation="h", text="record_count", color_discrete_sequence=["#0f2942"])
            fig_f5.update_traces(textposition="outside", cliponaxis=False)
            fig_f5.update_layout(yaxis={"title": ""}, xaxis={"title": "Collected Records"})
            st.plotly_chart(format_chart(fig_f5, "5. Records Collected by State (Data Completeness)"), use_container_width=True)

    with r3_c2:
        daily_ingest = filtered_df.groupby(pd.Grouper(key="analysis_date", freq="D")).size().reset_index(name="record_count")
        if not daily_ingest.empty:
            fig_f6 = px.line(daily_ingest, x="analysis_date", y="record_count", markers=True, color_discrete_sequence=["#0d9488"])
            fig_f6.update_layout(xaxis_title="Date", yaxis_title="Records Collected")
            st.plotly_chart(format_chart(fig_f6, "Daily Data Ingestion Trend (Pipeline Reliability)"), use_container_width=True)