import pandas as pd


# --------------------------------------------------
# 1. Prepare and clean data
# --------------------------------------------------

def prepare_data(df):
    df = df.copy()

    date_columns = [
        "full_date",
        "observation_timestamp",
        "collected_at"
    ]

    for column in date_columns:
        if column in df.columns:
            df[column] = pd.to_datetime(df[column], errors="coerce")

    numeric_columns = [
        "demand_mw",
        "peak_mw",
        "frequency_hz"
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["state_name", "demand_mw"])

    df["analysis_date"] = df["observation_timestamp"].fillna(df["full_date"])
    df = df.dropna(subset=["analysis_date"])

    return df


# --------------------------------------------------
# 2. Latest demand KPIs (Excluding "All India" skew)
# --------------------------------------------------

def get_latest_kpis(df):
    # Separate individual states from "All India" aggregate rows for accurate state KPIs
    state_only_df = df[df["state_name"].str.strip().str.lower() != "all india"]
    target_df = state_only_df if not state_only_df.empty else df

    latest_times = target_df.groupby("state_name")["analysis_date"].transform("max")
    latest_df = target_df[target_df["analysis_date"] == latest_times]

    latest_state = (
        latest_df.groupby("state_name", as_index=False)
        .agg(
            demand_mw=("demand_mw", "mean"),
            peak_mw=("peak_mw", "mean"),
            frequency_hz=("frequency_hz", "mean")
        )
    )

    valid_demand = latest_state["demand_mw"].dropna()
    valid_peak = latest_state["peak_mw"].dropna()
    valid_frequency = target_df["frequency_hz"].dropna()

    total_demand = valid_demand.sum()
    average_demand = target_df["demand_mw"].mean() if not target_df.empty else 0.0
    maximum_demand = target_df["demand_mw"].max() if not target_df.empty else 0.0
    minimum_demand = target_df["demand_mw"].min() if not target_df.empty else 0.0
    average_frequency = valid_frequency.mean() if not valid_frequency.empty else 50.000

    total_peak = valid_peak.sum()
    peak_utilization = (total_demand / total_peak) * 100 if total_peak > 0 else 0.0

    latest_timestamp = target_df["analysis_date"].max()

    return {
        "total_demand": total_demand,
        "average_demand": average_demand,
        "maximum_demand": maximum_demand,
        "minimum_demand": minimum_demand,
        "average_frequency": average_frequency,
        "peak_utilization": peak_utilization,
        "latest_timestamp": latest_timestamp,
        "state_count": target_df["state_name"].nunique()
    }


# --------------------------------------------------
# 3. State-wise demand analysis
# --------------------------------------------------

def get_state_analysis(df):
    state_only_df = df[df["state_name"].str.strip().str.lower() != "all india"]
    target_df = state_only_df if not state_only_df.empty else df

    state_analysis = (
        target_df.groupby("state_name", as_index=False)
        .agg(
            average_demand=("demand_mw", "mean"),
            average_peak=("peak_mw", "mean"),
            maximum_demand=("demand_mw", "max"),
            average_frequency=("frequency_hz", "mean"),
            record_count=("demand_mw", "count")
        )
    )

    state_analysis["headroom_mw"] = (
        state_analysis["average_peak"] - state_analysis["average_demand"]
    )

    state_analysis["peak_utilization"] = (
        state_analysis["average_demand"]
        / state_analysis["average_peak"].replace(0, pd.NA)
    ) * 100

    state_analysis = state_analysis.sort_values("average_demand", ascending=False)
    return state_analysis


# --------------------------------------------------
# 4. Daily electricity demand trend
# --------------------------------------------------

def get_trend_analysis(df):
    state_only_df = df[df["state_name"].str.strip().str.lower() != "all india"]
    target_df = state_only_df if not state_only_df.empty else df

    state_daily = (
        target_df.groupby([pd.Grouper(key="analysis_date", freq="D"), "state_name"])
        .agg(
            demand_mw=("demand_mw", "mean"),
            peak_mw=("peak_mw", "mean")
        )
        .reset_index()
    )

    trend_data = (
        state_daily.groupby("analysis_date", as_index=False)
        .agg(
            average_demand=("demand_mw", "mean"),
            average_peak=("peak_mw", "mean"),
            maximum_state_demand=("demand_mw", "max"),
            minimum_state_demand=("demand_mw", "min")
        )
    )

    return trend_data.dropna(subset=["average_demand"])


# --------------------------------------------------
# 5. Actual demand vs peak demand
# --------------------------------------------------

def get_demand_comparison(df):
    state_only_df = df[df["state_name"].str.strip().str.lower() != "all india"]
    target_df = state_only_df if not state_only_df.empty else df

    comparison = (
        target_df.groupby("state_name", as_index=False)
        .agg(
            actual_demand=("demand_mw", "mean"),
            peak_demand=("peak_mw", "mean")
        )
    )

    comparison = comparison.melt(
        id_vars="state_name",
        value_vars=["actual_demand", "peak_demand"],
        var_name="Demand Type",
        value_name="Demand (MW)"
    )

    comparison["Demand Type"] = comparison["Demand Type"].map({
        "actual_demand": "Actual Demand",
        "peak_demand": "Peak Demand"
    })

    return comparison.dropna(subset=["Demand (MW)"])


# --------------------------------------------------
# 6. Top and bottom states
# --------------------------------------------------

def get_top_states(state_analysis):
    return state_analysis.head(10).sort_values("average_demand")


def get_bottom_states(state_analysis):
    return state_analysis.tail(10).sort_values("average_demand")


# --------------------------------------------------
# 7. Peak utilization analysis
# --------------------------------------------------

def get_utilization_analysis(state_analysis):
    result = state_analysis.dropna(subset=["peak_utilization"]).copy()
    return result.sort_values("peak_utilization", ascending=False)


# --------------------------------------------------
# 8. Grid frequency trend
# --------------------------------------------------

def get_frequency_trend(df):
    frequency_df = df.dropna(subset=["frequency_hz"]).copy()

    if frequency_df.empty:
        return pd.DataFrame(columns=["analysis_date", "average_frequency"])

    state_daily = (
        frequency_df.groupby([pd.Grouper(key="analysis_date", freq="D"), "state_name"])
        .agg(frequency_hz=("frequency_hz", "mean"))
        .reset_index()
    )

    frequency_trend = (
        state_daily.groupby("analysis_date", as_index=False)
        .agg(average_frequency=("frequency_hz", "mean"))
    )

    return frequency_trend.dropna()


# --------------------------------------------------
# 9. Monthly electricity demand analysis
# --------------------------------------------------

def get_monthly_analysis(df):
    state_only_df = df[df["state_name"].str.strip().str.lower() != "all india"]
    monthly_df = (state_only_df if not state_only_df.empty else df).copy()

    monthly_df["month"] = monthly_df["analysis_date"].dt.to_period("M")

    state_monthly = (
        monthly_df.groupby(["month", "state_name"])
        .agg(
            demand_mw=("demand_mw", "mean"),
            peak_mw=("peak_mw", "mean")
        )
        .reset_index()
    )

    monthly_analysis = (
        state_monthly.groupby("month", as_index=False)
        .agg(
            average_demand=("demand_mw", "mean"),
            average_peak=("peak_mw", "mean")
        )
    )

    monthly_analysis["month"] = monthly_analysis["month"].astype(str)
    return monthly_analysis