"""CareFlow: hospital operations intelligence and decision-support prototype.
USA NHAMCS (patient flow, anomalies, capacity) and UK NHS England (forecast) stay separate."""
import re
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

import ollama_service

st.set_page_config(page_title="CareFlow | Hospital Operations Intelligence",
                   page_icon="🏥", layout="wide")

TEAL, NAVY, BLUE, GREY = "#0F766E", "#183044", "#3B82A0", "#94A3B8"
st.markdown(f"""<style>
.block-container {{padding-top:2.5rem; max-width:1250px}}
h1,h2,h3 {{color:{NAVY}}}
div[data-testid="stMetric"] {{background:#fff; border:1px solid #DCE7E7;
  border-top:3px solid {TEAL}; border-radius:12px; padding:16px 18px}}
div[data-testid="stVerticalBlockBorderWrapper"] {{background:#fff; border-radius:14px}}
.hero {{background:{NAVY}; color:#fff; border-radius:14px; padding:20px 26px; margin-bottom:18px}}
.hero b {{font-size:1.7rem}} .hero span {{display:block; color:#B8D8D5}}
</style>""", unsafe_allow_html=True)

# ---------- Data ----------
PROCESSED = Path(__file__).resolve().parents[1] / "Data" / "Processed"


@st.cache_data
def read_csv(path, modified):  # "modified" refreshes the cache when a file changes
    return pd.read_csv(path)


def load(name, columns):
    """Load a processed CSV and stop with a clear message if it is unusable."""
    path = PROCESSED / name
    if not path.exists():
        st.error(f"Required file not found: {path}")
        st.stop()
    try:
        data = read_csv(str(path), path.stat().st_mtime)
    except Exception as error:
        st.error(f"Unable to read {name}: {error}")
        st.stop()
    missing = set(columns) - set(data.columns)
    if missing:
        st.error(f"{name} is missing columns: {', '.join(sorted(missing))}")
        st.stop()
    return data


def main_data():
    return load("careflow_curated.csv", ["WAITTIME", "LOV", "ADMITHOS", "TRIAGE_CATEGORY"])


def hourly_data():
    return load("careflow_hourly_demand_profile.csv", ["ARRIVAL_HOUR", "demand_share_pct"])


def forecast_data():
    data = load("nhs_rgt_final_forecast.csv", ["forecast_month", "forecast_attendances"])
    data["forecast_month"] = pd.to_datetime(data["forecast_month"])
    return data.sort_values("forecast_month")


def anomaly_data():
    return load("careflow_wait_time_anomalies.csv", [])


def capacity_data():
    return load("careflow_capacity_simulation.csv",
                ["ARRIVAL_HOUR", "hourly_demand", "baseline_capacity",
                 "alternative_capacity", "baseline_shortfall", "alternative_shortfall"])


df = main_data()


# ---------- Helpers ----------
def show(chart, height=320):
    chart = (chart.properties(height=height).configure_view(strokeOpacity=0)
             .configure_axis(labelColor="#64748B", titleColor=NAVY, gridColor="#E8EEF1"))
    st.altair_chart(chart, width="stretch")


def ranked_bars(data, value, title, fmt, extra=()):
    bars = alt.Chart(data).mark_bar(color=TEAL, cornerRadiusEnd=4).encode(
        x=alt.X(f"{value}:Q", title=title),
        y=alt.Y("TRIAGE_CATEGORY:N", sort="-x", title=None, axis=alt.Axis(labelLimit=300)),
        tooltip=["TRIAGE_CATEGORY", alt.Tooltip(f"{value}:Q", format=fmt), *extra])
    labels = bars.mark_text(align="left", dx=5, color=NAVY).encode(
        text=alt.Text(f"{value}:Q", format=fmt))
    show(bars + labels)


def download(data, name, label="Download CSV"):
    st.download_button(label, data.to_csv(index=False).encode("utf-8"), name, "text/csv")


def kpis(items):
    for column, (label, value) in zip(st.columns(len(items)), items):
        column.metric(label, value)


def facts():
    """Verified statements, calculated from the files. Each is tagged with its source."""
    wait, los = df["WAITTIME"].dropna(), df["LOV"].dropna()
    hours = hourly_data()
    peak = hours.loc[hours["demand_share_pct"].idxmax()]
    flagged = len(anomaly_data())
    cap = capacity_data()
    base, alt_ = int(cap["baseline_shortfall"].sum()), int(cap["alternative_shortfall"].sum())
    cut = (base - alt_) / base * 100 if base else 0
    rate = flagged / len(wait) * 100 if len(wait) else 0
    months = "; ".join(f"{r.forecast_month:%B %Y}: {r.forecast_attendances:,.0f}"
                       for r in forecast_data().head(3).itertuples())
    usa, uk, sim = "USA NHAMCS", "UK NHS England", "Hypothetical simulation"
    return {
        "visits": (usa, f"The dataset has {len(df):,} ED visit records."),
        "wait": (usa, f"Average waiting time is {wait.mean():.2f} minutes; median is {wait.median():.2f} minutes."),
        "los": (usa, f"Average length of stay is {los.mean():.2f} minutes; median is {los.median():.2f} minutes."),
        "admission": (usa, f"The admission rate in the sample records is {df['ADMITHOS'].mean() * 100:.2f}%."),
        "peak": (usa, f"Survey-weighted demand peaks at hour {int(peak['ARRIVAL_HOUR'])} with {peak['demand_share_pct']:.2f}% of demand."),
        "anomaly": (usa, f"The IQR method flagged {flagged:,} of {len(wait):,} valid waiting-time records ({rate:.2f}%), threshold 90 minutes. These are outliers, not confirmed failures."),
        "forecast": (uk, f"Holt-Winters Additive monthly Type 1 attendance forecasts are {months}."),
        "capacity": (sim, f"The alternative staffing scenario changes simulated shortfall hours from {base} to {alt_}, a {cut:.2f}% reduction. This is not a measured drop in waiting time."),
    }


# Extra evidence for "why" and summary questions, prepared by Python
def insights(f):
    wait = df["WAITTIME"].dropna()
    above = (wait > wait.mean()).mean() * 100
    triage = df.groupby("TRIAGE_CATEGORY")["WAITTIME"].mean().dropna()
    usa, sim = "USA NHAMCS", "Hypothetical simulation"
    f["skew"] = (usa, f"{f['wait'][1]} Only {above:.2f}% of valid waits are above the average. "
                      "A smaller group of long waits pulls the average above the median. "
                      "The data shown does not explain why those waits are long.")
    f["triage"] = (usa, f"The highest average waiting time by triage is {triage.max():.2f} minutes, "
                        f"in the category {triage.idxmax()}.")
    cap = capacity_data()
    more = int((cap["hourly_demand"] > cap["baseline_capacity"] + 2).sum())
    now = int((cap["hourly_demand"] > cap["baseline_capacity"]).sum())
    f["increase"] = (sim, "In a simulated scenario with capacity raised by 2 patients in every hour, "
                          f"shortfall hours change from {now} to {more}.")
    f["method"] = (usa, "Waiting-time outliers use the IQR method with a 90 minute threshold. Overview "
                        "averages are unweighted sample statistics, while hourly demand is survey-weighted. "
                        f"{df['WAITTIME'].isna().sum():,} of {len(df):,} records have no waiting time and are excluded.")
    return f


# Questions that need several facts
TOPICS = {
    r"limitation|methodolog|methods": ["method"],
    r"why.*(average|mean)|median": ["skew"],
    r"bottleneck|pressure": ["peak", "triage", "capacity"],
    r"summar|insight|administrator": ["wait", "peak", "anomaly", "capacity", "forecast"],
    r"(increase|raise|more).*(capacity|staff)|(capacity|staff).*(increase)": ["increase"],
}


# Level 2: transparent keyword matching (rule-based, not an LLM)
INTENTS = {
    "anomaly": r"anomal|unusual|outlier|flag",
    "wait": r"wait",
    "los": r"length of stay|\blos\b|stay",
    "admission": r"admi",
    "peak": r"peak|busiest|hour of|which hour",
    "forecast": r"forecast|predict|next .*month|attendance",
    "capacity": r"capacity|staff|shortfall|scenario",
    "visits": r"how many (visits|records|patients)|total (visits|records)",
}


def match_intents(question):
    q = question.lower()
    if re.search(r"diagnos|treat|medicine|symptom|prescri", q):
        return None
    if re.search(r"region", q):
        return []
    for pattern, keys in TOPICS.items():
        if re.search(pattern, q):
            return keys
    found = [key for key, pattern in INTENTS.items() if re.search(pattern, q)]
    if "anomaly" in found and "wait" in found:
        found.remove("wait")
    return found


# What each role sees. This changes presentation only; it is not a login or permission system.
ADMIN, MANAGER, ANALYST = "Hospital Administrator", "Department Manager", "Data Analyst"
CAP_Q = "What happens if hourly capacity increases?"
ROLES = {
    ADMIN: {"lead": "Focus on overall performance, resource planning and management summaries.",
            "summary": ["visits", "wait", "admission", "forecast", "capacity"],
            "questions": ["Summarise the insights for a hospital administrator.",
                          "What are the main operational bottlenecks?",
                          "Explain the latest demand forecast.", CAP_Q]},
    MANAGER: {"lead": "Focus on patient flow, waiting, hourly demand and operational pressure.",
              "summary": ["peak", "wait", "los", "triage", "capacity"],
              "questions": ["Summarise the insights for a department manager.",
                            "Which hour has the peak demand?",
                            "What are the main operational bottlenecks?", CAP_Q]},
    ANALYST: {"lead": "Focus on statistics, methods, outliers and data limitations.",
              "summary": ["skew", "anomaly", "forecast", "method"],
              "questions": ["Why is the average waiting time higher than the median?",
                            "What does the anomaly detection result indicate?",
                            "Explain the latest demand forecast.",
                            "What are the methods and data limitations?"]},
}
NOTES = {  # one contextual line per role and section
    "Executive Overview": ("Start with the management briefing and report.",
                           "Check demand peaks and pressure indicators.",
                           "Check how each statistic is calculated and what is missing."),
    "Patient Flow": ("Use these measures as a view of overall performance.",
                     "Filter by triage to see where waits and stays are longest.",
                     "Compare average with median; long waits skew the distribution."),
    "Demand Forecasting": ("Use the monthly forecast as one input to resource planning.",
                           "Monthly totals cannot guide hourly rostering.",
                           "Holt-Winters Additive point forecasts; no intervals are shown here."),
    "Anomaly Monitoring": ("The anomaly rate is a review indicator, not a failure count.",
                           "Flagged waits are cases to check; causes are not shown.",
                           "IQR method with a 90 minute threshold; outliers are not errors."),
    "Capacity Simulator": ("Compare extra staff-hours with shortfall hours for planning.",
                           "Look at which hours demand exceeds capacity.",
                           "Hypothetical model with assumed arrivals and service rate."),
    "AI Analytics Assistant": ("Suggested questions support management decisions.",
                               "Suggested questions cover flow and pressure.",
                               "Suggested questions cover statistics and limitations."),
}


# ---------- Sidebar ----------
st.sidebar.title("🏥 CareFlow")
st.sidebar.caption("Hospital Operations Intelligence")
section = st.sidebar.radio("Navigation", [
    "Executive Overview", "Patient Flow", "Demand Forecasting",
    "Anomaly Monitoring", "Capacity Simulator", "AI Analytics Assistant"])
st.sidebar.divider()
role = st.sidebar.selectbox("User role", list(ROLES))
st.sidebar.success("USA NHAMCS dataset loaded")
st.sidebar.caption(f"{len(df):,} records | {len(df.columns)} columns")

st.markdown(f'<div class="hero"><b>{section}</b><span>CareFlow decision support, viewing as {role}</span></div>',
            unsafe_allow_html=True)

st.info(f"**{role} view:** {NOTES[section][list(ROLES).index(role)]}")

# ---------- 1. Executive overview ----------
if section == "Executive Overview":
    kpis([("Total ED visits", f"{len(df):,}"),
          ("Average waiting time", f"{df['WAITTIME'].mean():.2f} min"),
          ("Average length of stay", f"{df['LOV'].mean():.2f} min"),
          ("Admission rate", f"{df['ADMITHOS'].mean() * 100:.2f}%")])
    st.caption("USA NHAMCS. These four values are unweighted sample statistics.")

    f = facts()
    brief = insights(dict(f))
    cap, wait = capacity_data(), df["WAITTIME"]
    short = int(cap["baseline_shortfall"].sum())
    peak = hourly_data().set_index("ARRIVAL_HOUR")["demand_share_pct"].idxmax()
    st.subheader(f"{role} focus")
    if role == ADMIN:
        kpis([("Baseline shortfall hours (simulated)", short),
              ("Alternative shortfall hours (simulated)", int(cap["alternative_shortfall"].sum()))])
    elif role == MANAGER:
        kpis([("Peak demand hour", f"{int(peak):02d}:00"), ("Median waiting time", f"{wait.median():.2f} min"),
              ("Shortfall hours (simulated)", short)])
    else:
        kpis([("Valid waiting times", f"{wait.count():,}"), ("Missing waiting times", f"{wait.isna().sum():,}"),
              ("Waiting-time outliers", f"{len(anomaly_data()):,}")])
    with st.container(border=True):
        st.subheader(f"Briefing for the {role}")
        st.write(ROLES[role]["lead"])
        for key in ROLES[role]["summary"]:
            st.markdown(f"- **{brief[key][0]}:** {brief[key][1]}")
        report = "# CareFlow management report\n"
        for source in ["USA NHAMCS", "UK NHS England", "Hypothetical simulation"]:
            report += f"\n## {source}\n" + "".join(f"- {t}\n" for s, t in f.values() if s == source)
        report += "\nOperational decision-support prototype. Not for clinical use.\n"
        st.download_button("Download management report", report, "careflow_report.md", "text/markdown")

    hours = hourly_data()
    with st.container(border=True):
        st.subheader("Hourly ED demand")
        show(alt.Chart(hours).mark_bar(color=TEAL, cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
            x=alt.X("ARRIVAL_HOUR:O", title="Arrival hour", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("demand_share_pct:Q", title="Weighted demand share (%)"),
            tooltip=["ARRIVAL_HOUR", alt.Tooltip("demand_share_pct:Q", format=".2f")]))
        high = hours.loc[hours["demand_share_pct"].idxmax()]
        low = hours.loc[hours["demand_share_pct"].idxmin()]
        st.info(f"Highest weighted demand is at {int(high['ARRIVAL_HOUR']):02d}:00 ({high['demand_share_pct']:.2f}%). "
                f"Lowest is at {int(low['ARRIVAL_HOUR']):02d}:00 ({low['demand_share_pct']:.2f}%).")
        st.caption("Survey-weighted USA NHAMCS visits, not raw record counts.")

# ---------- 2. Patient flow ----------
elif section == "Patient Flow":
    options = sorted(df["TRIAGE_CATEGORY"].dropna().unique())
    chosen = st.multiselect("Filter by triage category", options, placeholder="All categories")
    view = df[df["TRIAGE_CATEGORY"].isin(chosen)] if chosen else df
    st.caption(f"Showing {len(view):,} of {len(df):,} visits. Missing values are excluded.")
    for column, title in [("WAITTIME", "Waiting time"), ("LOV", "Length of stay")]:
        values = view[column].dropna()
        st.subheader(title)
        if values.empty:
            st.warning("No values for this filter.")
            continue
        kpis([("Average", f"{values.mean():.2f} min"), ("Median", f"{values.median():.2f} min"),
              ("Maximum", f"{values.max():.0f} min")])
        with st.container(border=True):
            if column == "WAITTIME":
                st.markdown("#### Average waiting time by triage")
                grouped = view.groupby("TRIAGE_CATEGORY")[column].mean().dropna().reset_index()
                ranked_bars(grouped, column, "Minutes", ".1f")
            else:
                st.markdown("#### Length of stay distribution")
                show(alt.Chart(values.to_frame("LOS")).mark_bar(color=BLUE).encode(
                    x=alt.X("LOS:Q", bin=alt.Bin(maxbins=30), title="Minutes"),
                    y=alt.Y("count():Q", title="Visits"), tooltip=["count():Q"]))
    download(view, "careflow_filtered_visits.csv", "Download filtered visits")
    if role == "Data Analyst":
        with st.expander("Data preview and summary statistics"):
            st.dataframe(view.head(100))
            st.dataframe(view[["WAITTIME", "LOV"]].describe())

# ---------- 3. Forecast ----------
elif section == "Demand Forecasting":
    st.info("**Source:** NHS England, Cambridge University Hospitals (RGT), UK. Separate from the USA analysis.")
    fc = forecast_data()
    kpis([(f"{r.forecast_month:%B %Y}", f"{r.forecast_attendances:,.0f}") for r in fc.head(3).itertuples()])
    fc["label"] = fc["forecast_month"].dt.strftime("%b %Y")
    with st.container(border=True):
        st.subheader("Monthly Type 1 attendance forecast")
        show(alt.Chart(fc).mark_line(color=TEAL, strokeWidth=3, point=True).encode(
            x=alt.X("label:N", sort=None, title="Month", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("forecast_attendances:Q", title="Predicted attendances", scale=alt.Scale(zero=False)),
            tooltip=["label", alt.Tooltip("forecast_attendances:Q", format=",.0f")]))
        st.caption("The vertical axis does not start at zero, so small changes look larger.")
    if len(fc) > 1:
        first, last = fc["forecast_attendances"].iloc[0], fc["forecast_attendances"].iloc[-1]
        st.markdown(f"**Explanation:** the forecast changes by {(last - first) / first * 100:+.1f}% from "
                    f"{fc['label'].iloc[0]} to {fc['label'].iloc[-1]}. Holt-Winters Additive combines level, "
                    "trend and seasonal patterns. These are point forecasts, not guaranteed outcomes.")
    download(fc.drop(columns="label"), "nhs_forecast.csv")

# ---------- 4. Anomalies ----------
elif section == "Anomaly Monitoring":
    records, valid = anomaly_data(), df["WAITTIME"].notna().sum()
    kpis([("Anomaly threshold", "90 min"), ("Flagged records", f"{len(records):,}"),
          ("Anomaly rate", f"{len(records) / valid * 100 if valid else 0:.2f}%")])
    st.caption("IQR statistical outliers: cases to investigate, not confirmed operational failures.")
    summary = load("careflow_anomaly_triage_summary.csv",
                   ["TRIAGE_CATEGORY", "total_records", "flagged_records", "flagged_percent"])
    with st.container(border=True):
        st.subheader("Anomalies by triage category")
        ranked_bars(summary, "flagged_percent", "Flagged records (%)", ".2f",
                    ["total_records", "flagged_records"])
    if "TRIAGE_CATEGORY" in records.columns:
        chosen = st.multiselect("Filter flagged records", sorted(records["TRIAGE_CATEGORY"].dropna().unique()),
                                placeholder="All categories")
        if chosen:
            records = records[records["TRIAGE_CATEGORY"].isin(chosen)]
    st.dataframe(records.head(200))
    download(records, "careflow_flagged_records.csv", "Download flagged records")

# ---------- 5. Capacity simulator ----------
elif section == "Capacity Simulator":
    cap = capacity_data().copy()
    st.warning("Hypothetical scenario. Defaults: 200 daily arrivals, 2 patients per staff member per hour.")
    with st.container(border=True):
        a, b = st.columns(2)
        arrivals = a.slider("Daily arrivals", 100, 400, 200, 10)
        rate = b.slider("Patients per staff member per hour", 1.0, 4.0, 2.0, 0.25)
        staff = a.slider("Baseline staff per hour", 1, 15, 5)
        extra = b.slider("Extra staff in the alternative", 0, 10, 2)
        start, end = st.slider("Hours covered by extra staff (inclusive)", 0, 23, (10, 19))
    cap["Estimated demand"] = cap["hourly_demand"] * arrivals / 200
    cap["Baseline capacity"] = staff * rate
    cap["Alternative capacity"] = cap["Baseline capacity"] + cap["ARRIVAL_HOUR"].between(start, end) * extra * rate
    short_a = int((cap["Estimated demand"] > cap["Baseline capacity"]).sum())
    short_b = int((cap["Estimated demand"] > cap["Alternative capacity"]).sum())
    kpis([("Baseline shortfall hours", short_a), ("Alternative shortfall hours", short_b),
          ("Shortfall hour reduction", f"{(short_a - short_b) / short_a * 100 if short_a else 0:.2f}%"),
          ("Extra staff-hours", extra * int(cap['ARRIVAL_HOUR'].between(start, end).sum()))])
    cols = ["Estimated demand", "Baseline capacity", "Alternative capacity"]
    long = cap.melt("ARRIVAL_HOUR", cols, "Measure", "Patients")
    with st.container(border=True):
        st.subheader("Hourly demand against capacity")
        show(alt.Chart(long).mark_line(point=True, strokeWidth=3).encode(
            x=alt.X("ARRIVAL_HOUR:Q", title="Arrival hour", scale=alt.Scale(domain=[0, 23])),
            y=alt.Y("Patients:Q", title="Patients per hour"),
            color=alt.Color("Measure:N", scale=alt.Scale(domain=cols, range=[TEAL, GREY, "#3B82F6"]),
                            legend=alt.Legend(orient="top", title=None)),
            tooltip=["ARRIVAL_HOUR", "Measure", alt.Tooltip("Patients:Q", format=".2f")]), 350)
    st.caption("Counts simulated shortfall hours, not measured waiting-time improvement.")
    download(cap[["ARRIVAL_HOUR", *cols]], "capacity_scenario.csv", "Download this scenario")

# ---------- 6. Assistant ----------
else:
    st.caption("Python finds and calculates the facts. The local model only explains them.")
    ready, message = ollama_service.status()
    left, retry, clear = st.columns([4, 1, 1])
    (left.success if ready else left.warning)(message)
    retry.button("Retry")  # any click reruns the page and checks again
    if clear.button("Clear chat"):
        st.session_state.chat = []
    use_llm = st.toggle("Use local AI model", value=True) and ready
    history = st.session_state.setdefault("chat", [])

    suggestions = ROLES[role]["questions"]
    picked = None
    columns = st.columns(2)
    for i, text in enumerate(suggestions):
        if columns[i % 2].button(text, key=f"q{i}_{role}", width="stretch"):
            picked = text
    question = st.chat_input("Ask about CareFlow results") or picked

    for item in history:
        st.chat_message("user").write(item["question"])
        with st.chat_message("assistant"):
            st.write(item["answer"])
            st.caption(item["note"])

    if question:
        st.chat_message("user").write(question)
        found, f = match_intents(question), insights(facts())
        summary = bool(found) and re.search(r"summar|insight", question.lower())
        if summary:
            found = ROLES[role]["summary"]
        with st.chat_message("assistant"):
            note = "Rule-based answer."
            if found is None:
                answer = "I cannot give diagnosis or treatment advice."
            elif not found:
                answer = "I have no verified result for that. Regional comparisons are not available."
            else:
                kind = {"USA NHAMCS": "Observed data (USA NHAMCS)",
                        "UK NHS England": "Forecast (UK NHS England)",
                        "Hypothetical simulation": "Hypothetical simulation, not measured"}
                evidence = "\n\n".join(f"**{kind[f[k][0]]}:** {f[k][1]}" for k in found)
                if "triage" in found:
                    evidence += ("\n\n**Insufficient evidence:** these are signs of pressure, not proven "
                                 "bottlenecks. They do not show what causes waiting or that staffing is insufficient.")
                if "increase" in found:
                    evidence += ("\n\n**Insufficient evidence:** this does not show that more patients would be "
                                 "treated, that space would improve or that waits would fall.")
                if "forecast" in found:
                    evidence += ("\n\nThese are point forecasts from past monthly attendance, "
                                 "not guaranteed outcomes.")
                if found == ["anomaly"]:  # the summary already states what a flag means
                    evidence += ("\n\nA flagged record has a waiting time that is unusual compared with the rest. "
                                 "It is a case to check. These results do not show why it happened.")
                if summary:
                    evidence = f"**Summary for the {role}.** {ROLES[role]['lead']}\n\n" + evidence
                answer = evidence
                sources = ", ".join(dict.fromkeys(f[k][0] for k in found))
                note = f"Rule-based answer. Source: {sources}."
                mixed = len({f[k][0] == "UK NHS England" for k in found}) > 1
                if mixed:
                    note += " USA and UK results are separate; do not compare them."
                elif use_llm and not {"skew", "forecast", "anomaly"} & set(found) and all(f[k][0] != "Hypothetical simulation" for k in found):
                    # The 1B model added wrong reasoning to these, so Python writes them
                    try:
                        with st.spinner("Local model is writing..."):
                            answer = ollama_service.explain(question, " ".join(f[k][1] for k in found), role)
                        note = f"Generated locally by {ollama_service.MODEL} for the {role}. Check against the facts. Source: {sources}."
                    except Exception as error:
                        note += f" Local model not used: {error}."
            st.write(answer)
            st.caption(note)
            history.append({"question": question, "answer": answer, "note": note})
            del history[:-10]  # keep memory small
            if found and not answer.startswith("**"):
                with st.expander("Verified facts used"):
                    for k in found:
                        st.write(f[k][1])

st.divider()
st.caption("CareFlow | Operational decision-support prototype, not a clinical system | Portfolio project 2026")
