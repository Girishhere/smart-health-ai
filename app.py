"""
Real-Time Health Center Management Dashboard
PHC & CHC Monitoring System with AI Alerts
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import random

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Health Center Management Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* { font-family: 'Inter', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #0d1117 0%, #0f172a 50%, #0d1117 100%);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%) !important;
    border-right: 1px solid #334155;
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }

.main .block-container { padding-top: 1rem; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

.kpi-card {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 4px;
    height: 100%;
    border-radius: 16px 0 0 16px;
}
.kpi-card.green::before  { background: linear-gradient(180deg, #22c55e, #16a34a); }
.kpi-card.blue::before   { background: linear-gradient(180deg, #3b82f6, #2563eb); }
.kpi-card.amber::before  { background: linear-gradient(180deg, #f59e0b, #d97706); }
.kpi-card.red::before    { background: linear-gradient(180deg, #ef4444, #dc2626); }
.kpi-card.purple::before { background: linear-gradient(180deg, #a855f7, #9333ea); }

.kpi-label  { color: #94a3b8; font-size: 0.78rem; font-weight: 500; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 6px; }
.kpi-value  { color: #f8fafc; font-size: 2rem; font-weight: 700; line-height: 1; }
.kpi-delta  { font-size: 0.78rem; margin-top: 6px; }
.kpi-icon   { position: absolute; right: 20px; top: 20px; font-size: 2rem; opacity: 0.25; }

.alert-critical {
    background: linear-gradient(135deg, #1c0a0a 0%, #2d1515 100%);
    border: 1px solid #7f1d1d;
    border-left: 4px solid #ef4444;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    color: #fca5a5;
}
.alert-warning {
    background: linear-gradient(135deg, #1c1400 0%, #2d2200 100%);
    border: 1px solid #78350f;
    border-left: 4px solid #f59e0b;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    color: #fcd34d;
}
.alert-info {
    background: linear-gradient(135deg, #0a1628 0%, #0f2844 100%);
    border: 1px solid #1e3a5f;
    border-left: 4px solid #3b82f6;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    color: #93c5fd;
}
.alert-success {
    background: linear-gradient(135deg, #071a0e 0%, #0d2e1a 100%);
    border: 1px solid #14532d;
    border-left: 4px solid #22c55e;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    color: #86efac;
}
.alert-title { font-weight: 600; font-size: 0.92rem; margin-bottom: 4px; }
.alert-body  { font-size: 0.83rem; opacity: 0.9; line-height: 1.5; }

.section-header {
    color: #e2e8f0;
    font-size: 1.05rem;
    font-weight: 600;
    padding-bottom: 8px;
    border-bottom: 1px solid #334155;
    margin-bottom: 16px;
}

.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}
.badge-critical { background: #7f1d1d; color: #fca5a5; }
.badge-warning  { background: #78350f; color: #fcd34d; }
.badge-good     { background: #14532d; color: #86efac; }
.badge-info     { background: #1e3a5f; color: #93c5fd; }

.timestamp {
    color: #64748b;
    font-size: 0.75rem;
    text-align: right;
    padding: 4px 0;
}

@keyframes pulse-red {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}
.pulse { animation: pulse-red 1.8s ease-in-out infinite; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SEED & CONSTANTS
# ─────────────────────────────────────────────
np.random.seed(42)
random.seed(42)

PHC_NAMES = [
    "PHC Rampur", "PHC Sundernagar", "PHC Kotla", "PHC Balughat",
    "PHC Nangal Chaudhary", "PHC Moradabad East", "PHC Bhimtal",
    "PHC Srinagar (U)", "PHC Haldwani West", "PHC Rudrapur South",
]
CHC_NAMES = [
    "CHC Sector-12", "CHC Laksar", "CHC Jaspur",
    "CHC Kichha", "CHC Kashipur", "CHC Rudrapur",
]

DISTRICTS = {
    "PHC Rampur": "Rampur", "PHC Sundernagar": "Mandi", "PHC Kotla": "Bilaspur",
    "PHC Balughat": "Haridwar", "PHC Nangal Chaudhary": "Mahendragarh",
    "PHC Moradabad East": "Moradabad", "PHC Bhimtal": "Nainital",
    "PHC Srinagar (U)": "Pauri", "PHC Haldwani West": "Nainital",
    "PHC Rudrapur South": "Udham Singh Nagar",
    "CHC Sector-12": "Dehradun", "CHC Laksar": "Haridwar",
    "CHC Jaspur": "Udham Singh Nagar", "CHC Kichha": "Udham Singh Nagar",
    "CHC Kashipur": "Udham Singh Nagar", "CHC Rudrapur": "Udham Singh Nagar",
}

TEST_KITS = [
    "Rapid Malaria Kit", "HIV Test Kit", "TB Sputum Kit",
    "Dengue NS1 Kit", "Pregnancy Test Kit", "Blood Glucose Kit",
]
MEDICINES = [
    "ORS Sachets", "Paracetamol 500mg", "Amoxicillin 250mg",
    "Iron & Folic Acid", "Vitamin A Capsules", "Metronidazole",
]

# ─────────────────────────────────────────────
# DATA GENERATORS
# ─────────────────────────────────────────────

def generate_center_data():
    all_centers = PHC_NAMES + CHC_NAMES
    data = []
    rng = random.Random(42)
    for name in all_centers:
        is_chc = name.startswith("CHC")
        total_beds = rng.randint(20, 35) if is_chc else rng.randint(6, 12)
        occupied_beds = rng.randint(0, total_beds)
        total_doctors = rng.randint(3, 8) if is_chc else rng.randint(1, 3)
        present_doctors = rng.randint(0, total_doctors)
        data.append({
            "Center": name,
            "Type": "CHC" if is_chc else "PHC",
            "District": DISTRICTS[name],
            "Total Beds": total_beds,
            "Occupied Beds": occupied_beds,
            "Available Beds": total_beds - occupied_beds,
            "Bed Occupancy (%)": round((occupied_beds / total_beds) * 100, 1),
            "Total Doctors": total_doctors,
            "Doctors Present": present_doctors,
            "Doctor Attendance (%)": round((present_doctors / total_doctors) * 100, 1),
            "Today's OPD": rng.randint(30, 300) if is_chc else rng.randint(15, 120),
            "Today's IPD": rng.randint(2, 20) if is_chc else rng.randint(0, 6),
            "Ambulance Available": rng.choice([True, True, False]),
            "Lab Functional": rng.choice([True, True, True, False]),
        })
    return pd.DataFrame(data)


def generate_kit_stock():
    records = []
    rng = random.Random(99)
    for center in PHC_NAMES + CHC_NAMES:
        for kit in TEST_KITS:
            max_stock = 200 if center.startswith("CHC") else 100
            stock = rng.randint(0, max_stock)
            threshold = int(max_stock * 0.2)
            records.append({
                "Center": center,
                "Kit": kit,
                "Stock": stock,
                "Max Capacity": max_stock,
                "Threshold": threshold,
                "Stock (%)": round(stock / max_stock * 100, 1),
                "Status": ("Critical" if stock <= threshold * 0.5
                           else ("Low" if stock <= threshold else "Adequate")),
            })
    return pd.DataFrame(records)


def generate_medicine_stock():
    records = []
    rng = random.Random(77)
    for center in PHC_NAMES + CHC_NAMES:
        for med in MEDICINES:
            max_stock = 1000 if center.startswith("CHC") else 500
            stock = rng.randint(0, max_stock)
            threshold = int(max_stock * 0.15)
            daily_use = rng.randint(10, 40)
            records.append({
                "Center": center,
                "Medicine": med,
                "Stock (Units)": stock,
                "Max Capacity": max_stock,
                "Threshold": threshold,
                "Stock (%)": round(stock / max_stock * 100, 1),
                "Days Remaining": round(stock / max(1, daily_use), 1),
                "Status": ("Critical" if stock <= threshold * 0.5
                           else ("Low" if stock <= threshold else "Adequate")),
            })
    return pd.DataFrame(records)


def generate_footfall_trend():
    dates = pd.date_range(end=datetime.today(), periods=30)
    records = []
    rng_np = np.random.RandomState(55)
    for center in PHC_NAMES[:5] + CHC_NAMES[:3]:
        base = random.randint(60, 200) if center.startswith("CHC") else random.randint(20, 80)
        for i, d in enumerate(dates):
            weekday_mult = 0.7 if d.weekday() >= 5 else 1.0
            noise = rng_np.normal(0, base * 0.1)
            trend = base * weekday_mult + noise + i * 0.3
            records.append({
                "Date": d,
                "Center": center,
                "Type": "CHC" if center.startswith("CHC") else "PHC",
                "OPD Count": max(0, int(trend)),
            })
    return pd.DataFrame(records)


def generate_forecast(center_name, days_ahead=14):
    rng_np = np.random.RandomState(abs(hash(center_name)) % (2**31))
    base = 90 if center_name.startswith("CHC") else 45
    dates = pd.date_range(start=datetime.today() + timedelta(days=1), periods=days_ahead)
    trend = np.linspace(0, 8, days_ahead)
    noise = rng_np.normal(0, base * 0.08, days_ahead)
    forecast = base + trend + noise
    lower = forecast * 0.88
    upper = forecast * 1.12
    return pd.DataFrame({
        "Date": dates,
        "Forecast": np.maximum(0, forecast).astype(int),
        "Lower Bound": np.maximum(0, lower).astype(int),
        "Upper Bound": np.maximum(0, upper).astype(int),
    })


def generate_ai_alerts(df_centers, df_kits):
    alerts = []
    rng = random.Random(11)

    # Critical bed occupancy
    for _, row in df_centers[df_centers["Bed Occupancy (%)"] >= 85].iterrows():
        alerts.append({
            "severity": "critical", "icon": "🚨",
            "title": f"Bed Overflow Risk — {row['Center']}",
            "body": (
                f"{row['Occupied Beds']}/{row['Total Beds']} beds occupied "
                f"({row['Bed Occupancy (%)']}%). AI recommends transferring stable patients "
                f"to nearby facilities. Nearest available: CHC Rudrapur ({rng.randint(4,8)} free beds)."
            ),
            "action": "Initiate patient transfer protocol",
        })

    # Doctor absenteeism
    for _, row in df_centers[df_centers["Doctor Attendance (%)"] < 60].iterrows():
        alerts.append({
            "severity": "warning", "icon": "⚠️",
            "title": f"Low Doctor Attendance — {row['Center']}",
            "body": (
                f"Only {row['Doctors Present']}/{row['Total Doctors']} doctors present "
                f"({row['Doctor Attendance (%)']}%). AI suggests deploying mobile medical "
                f"unit or reassigning a doctor from {rng.choice(PHC_NAMES + CHC_NAMES)}."
            ),
            "action": "Issue attendance advisory",
        })

    # Critical kit stockouts
    critical_kits = df_kits[df_kits["Status"] == "Critical"]
    for center, grp in critical_kits.groupby("Center"):
        kits_str = ", ".join(grp["Kit"].tolist()[:3])
        alerts.append({
            "severity": "critical", "icon": "🧪",
            "title": f"Stock-Out Alert — {center}",
            "body": (
                f"Critical low stock: {kits_str}. AI predicts complete stock-out in 3–5 days. "
                f"Recommending emergency requisition from district warehouse + redistribution "
                f"from surplus centers in {DISTRICTS.get(center, 'district')}."
            ),
            "action": "Raise emergency purchase order",
        })

    # Non-functional labs
    for _, row in df_centers[~df_centers["Lab Functional"]].iterrows():
        alerts.append({
            "severity": "warning", "icon": "🔬",
            "title": f"Lab Non-Functional — {row['Center']}",
            "body": (
                f"Laboratory at {row['Center']} is non-operational. Patients requiring "
                f"diagnostics must be redirected to {rng.choice(CHC_NAMES)}. "
                f"AI recommends scheduling technician visit within 24 hrs."
            ),
            "action": "Schedule maintenance team",
        })

    # Surplus capacity opportunities
    for _, row in df_centers[
        (df_centers["Bed Occupancy (%)"] < 60) &
        (df_centers["Doctor Attendance (%)"] >= 90)
    ].head(2).iterrows():
        alerts.append({
            "severity": "success", "icon": "✅",
            "title": f"Surplus Capacity Available — {row['Center']}",
            "body": (
                f"{row['Available Beds']} beds free, full doctor attendance. "
                f"AI suggests this center can absorb {rng.randint(2,5)} transferred patients "
                f"from overloaded facilities."
            ),
            "action": "Mark as receiving facility",
        })

    return alerts[:12]


# ─────────────────────────────────────────────
# CACHED DATA LOAD  (refreshes every 60 s)
# ─────────────────────────────────────────────
@st.cache_data(ttl=60)
def load_all_data():
    df_centers = generate_center_data()
    df_kits    = generate_kit_stock()
    df_meds    = generate_medicine_stock()
    df_footfall = generate_footfall_trend()
    alerts     = generate_ai_alerts(df_centers, df_kits)
    return df_centers, df_kits, df_meds, df_footfall, alerts


df_centers, df_kits, df_meds, df_footfall, alerts = load_all_data()

# ─────────────────────────────────────────────
# PLOTLY SHARED LAYOUT
# ─────────────────────────────────────────────
CHART_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#94a3b8", family="Inter"),
    margin=dict(l=10, r=10, t=10, b=10),
)
AXIS_STYLE = dict(showgrid=True, gridcolor="#1e293b", color="#64748b")

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:12px 0 20px 0;'>
        <div style='font-size:2.4rem;'>🏥</div>
        <div style='font-size:1.05rem; font-weight:700; color:#e2e8f0;'>HealthSync</div>
        <div style='font-size:0.72rem; color:#64748b; margin-top:2px;'>PHC & CHC Management Suite</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["📊 Overview", "🏥 Center Details", "🧪 Test Kits & Medicines",
         "📈 Forecasts", "🤖 AI Alerts"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("<div style='color:#64748b; font-size:0.75rem; margin-bottom:4px;'>Filters</div>",
                unsafe_allow_html=True)
    center_type = st.multiselect("Center Type", ["PHC", "CHC"], default=["PHC", "CHC"])
    district_list = sorted(set(DISTRICTS.values()))
    selected_districts = st.multiselect("District", district_list, default=district_list)

    st.markdown("---")
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown(
        f"<div class='timestamp'>Updated: {datetime.now().strftime('%d %b %Y, %H:%M:%S')}</div>",
        unsafe_allow_html=True,
    )

# Filtered DataFrame
df_filtered = df_centers[
    df_centers["Type"].isin(center_type) &
    df_centers["District"].isin(selected_districts)
]

# ─────────────────────────────────────────────
# GLOBAL HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div style='display:flex; align-items:center; gap:14px; margin-bottom:6px;'>
    <div style='font-size:2rem;'>🏥</div>
    <div>
        <div style='font-size:1.6rem; font-weight:700; color:#f8fafc; line-height:1.1;'>
            Health Center Management Dashboard
        </div>
        <div style='font-size:0.82rem; color:#64748b;'>
            Real-time monitoring · PHC &amp; CHC Network · AI-powered alerts
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

crit_count = sum(1 for a in alerts if a["severity"] == "critical")
if crit_count:
    st.markdown(
        f'<div class="alert-critical" style="margin-bottom:14px;">'
        f'<span class="pulse">🚨</span> '
        f'<strong>{crit_count} Critical Alert{"s" if crit_count > 1 else ""} Detected</strong>'
        f' — Immediate action required. Navigate to <em>🤖 AI Alerts</em> for details.</div>',
        unsafe_allow_html=True,
    )

# ═══════════════════════════════════════════════════════════════
# PAGE: OVERVIEW
# ═══════════════════════════════════════════════════════════════
if page == "📊 Overview":

    total_opd     = int(df_filtered["Today's OPD"].sum())
    avail_beds    = int(df_filtered["Available Beds"].sum())
    avg_occupancy = round(df_filtered["Bed Occupancy (%)"].mean(), 1)
    total_doctors = int(df_filtered["Total Doctors"].sum())
    present_doc   = int(df_filtered["Doctors Present"].sum())
    avg_attendance = round(df_filtered["Doctor Attendance (%)"].mean(), 1)
    critical_kits = int((df_kits["Status"] == "Critical").sum())
    amb_avail     = int(df_filtered["Ambulance Available"].sum())
    labs_ok       = int(df_filtered["Lab Functional"].sum())

    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        st.markdown(f"""
        <div class="kpi-card blue">
            <div class="kpi-icon">👤</div>
            <div class="kpi-label">Total OPD Today</div>
            <div class="kpi-value">{total_opd:,}</div>
            <div class="kpi-delta" style="color:#86efac;">+8% vs yesterday</div>
        </div>""", unsafe_allow_html=True)
    with k2:
        col = "red" if avg_occupancy > 80 else ("amber" if avg_occupancy > 65 else "green")
        st.markdown(f"""
        <div class="kpi-card {col}">
            <div class="kpi-icon">🛏️</div>
            <div class="kpi-label">Avg Bed Occupancy</div>
            <div class="kpi-value">{avg_occupancy}%</div>
            <div class="kpi-delta" style="color:#94a3b8;">{avail_beds} beds available</div>
        </div>""", unsafe_allow_html=True)
    with k3:
        col = "red" if avg_attendance < 65 else ("amber" if avg_attendance < 80 else "green")
        st.markdown(f"""
        <div class="kpi-card {col}">
            <div class="kpi-icon">👨‍⚕️</div>
            <div class="kpi-label">Doctor Attendance</div>
            <div class="kpi-value">{avg_attendance}%</div>
            <div class="kpi-delta" style="color:#94a3b8;">{present_doc}/{total_doctors} present</div>
        </div>""", unsafe_allow_html=True)
    with k4:
        col = "red" if critical_kits > 10 else ("amber" if critical_kits > 5 else "green")
        st.markdown(f"""
        <div class="kpi-card {col}">
            <div class="kpi-icon">🧪</div>
            <div class="kpi-label">Critical Kit Stockouts</div>
            <div class="kpi-value">{critical_kits}</div>
            <div class="kpi-delta" style="color:#fca5a5;">Across {len(PHC_NAMES+CHC_NAMES)} centers</div>
        </div>""", unsafe_allow_html=True)
    with k5:
        st.markdown(f"""
        <div class="kpi-card purple">
            <div class="kpi-icon">🚑</div>
            <div class="kpi-label">Ambulances Available</div>
            <div class="kpi-value">{amb_avail}</div>
            <div class="kpi-delta" style="color:#d8b4fe;">{labs_ok} labs functional</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 2: Bed Occupancy Bar + Gauges
    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown('<div class="section-header">🛏️ Bed Occupancy by Center</div>',
                    unsafe_allow_html=True)
        df_plot = df_filtered.sort_values("Bed Occupancy (%)", ascending=True)
        colors = ["#ef4444" if v >= 85 else ("#f59e0b" if v >= 65 else "#22c55e")
                  for v in df_plot["Bed Occupancy (%)"]]
        fig_beds = go.Figure(go.Bar(
            y=df_plot["Center"], x=df_plot["Bed Occupancy (%)"],
            orientation="h", marker_color=colors,
            text=[f"{v}%" for v in df_plot["Bed Occupancy (%)"]],
            textposition="outside", textfont=dict(color="#e2e8f0", size=11),
        ))
        fig_beds.add_vline(x=80, line_dash="dash", line_color="#ef4444",
                           annotation_text="Critical (80%)", annotation_font_color="#ef4444")
        fig_beds.update_layout(
            **CHART_BASE,
            xaxis=dict(**AXIS_STYLE, range=[0, 120], ticksuffix="%"),
            yaxis=dict(showgrid=False, color="#94a3b8", tickfont=dict(size=10)),
            height=380,
        )
        st.plotly_chart(fig_beds, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header">👨‍⚕️ Doctor Attendance</div>',
                    unsafe_allow_html=True)
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=avg_attendance,
            delta={"reference": 85, "suffix": "%",
                   "increasing": {"color": "#22c55e"},
                   "decreasing": {"color": "#ef4444"}},
            number={"suffix": "%", "font": {"size": 50, "color": "#f8fafc"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#64748b",
                         "tickfont": {"color": "#64748b"}},
                "bar": {"color": "#3b82f6"},
                "bgcolor": "#1e293b", "bordercolor": "#334155",
                "steps": [
                    {"range": [0, 60], "color": "#2d1515"},
                    {"range": [60, 80], "color": "#2d2200"},
                    {"range": [80, 100], "color": "#071a0e"},
                ],
                "threshold": {"line": {"color": "#22c55e", "width": 3},
                              "thickness": 0.8, "value": 85},
            },
            title={"text": "Avg Attendance Rate", "font": {"color": "#94a3b8", "size": 12}},
        ))
        fig_gauge.update_layout(
            **{k: v for k, v in CHART_BASE.items() if k != "margin"},
            margin=dict(l=20, r=20, t=30, b=10), height=200,
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

        st.markdown('<div class="section-header">🏥 Center Type Split</div>',
                    unsafe_allow_html=True)
        tc = df_filtered["Type"].value_counts()
        fig_pie = go.Figure(go.Pie(
            labels=tc.index, values=tc.values, hole=0.55,
            marker=dict(colors=["#3b82f6", "#a855f7"],
                        line=dict(color="#0f172a", width=2)),
            textfont=dict(color="#e2e8f0", size=12),
        ))
        fig_pie.update_layout(
            **{k: v for k, v in CHART_BASE.items() if k != "margin"},
            margin=dict(l=10, r=10, t=5, b=5),
            legend=dict(font=dict(color="#94a3b8")), height=170,
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    # Row 3: OPD Trend + Kit Summary
    c3, c4 = st.columns([3, 2])
    with c3:
        st.markdown('<div class="section-header">📈 OPD Footfall — Last 30 Days</div>',
                    unsafe_allow_html=True)
        fig_line = px.line(
            df_footfall, x="Date", y="OPD Count", color="Center",
            color_discrete_sequence=px.colors.qualitative.Set2,
        )
        fig_line.update_traces(line=dict(width=2))
        fig_line.update_layout(
            **CHART_BASE,
            xaxis=dict(**AXIS_STYLE), yaxis=dict(**AXIS_STYLE),
            legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8", size=10)),
            height=280,
        )
        st.plotly_chart(fig_line, use_container_width=True)

    with c4:
        st.markdown('<div class="section-header">🧪 Kit Stock Status Summary</div>',
                    unsafe_allow_html=True)
        ks = df_kits["Status"].value_counts().reset_index()
        ks.columns = ["Status", "Count"]
        cmap = {"Critical": "#ef4444", "Low": "#f59e0b", "Adequate": "#22c55e"}
        fig_kit = go.Figure(go.Bar(
            x=ks["Status"], y=ks["Count"],
            marker_color=[cmap.get(s, "#94a3b8") for s in ks["Status"]],
            text=ks["Count"], textposition="outside",
            textfont=dict(color="#e2e8f0"),
        ))
        fig_kit.update_layout(
            **CHART_BASE,
            xaxis=dict(showgrid=False, color="#64748b"),
            yaxis=dict(**AXIS_STYLE), height=280,
        )
        st.plotly_chart(fig_kit, use_container_width=True)

    # Row 4: District-level OPD heatmap
    st.markdown('<div class="section-header">🗺️ OPD Load by District</div>',
                unsafe_allow_html=True)
    dist_data = df_filtered.groupby(["District", "Type"])["Today's OPD"].sum().reset_index()
    fig_dist = px.bar(
        dist_data, x="District", y="Today's OPD", color="Type",
        color_discrete_map={"PHC": "#3b82f6", "CHC": "#a855f7"},
        barmode="stack",
        text_auto=True,
    )
    fig_dist.update_layout(
        **CHART_BASE,
        xaxis=dict(showgrid=False, color="#64748b", tickangle=-30),
        yaxis=dict(**AXIS_STYLE),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8")),
        height=280,
    )
    st.plotly_chart(fig_dist, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: CENTER DETAILS
# ═══════════════════════════════════════════════════════════════
elif page == "🏥 Center Details":
    st.markdown('<div class="section-header">🏥 Health Center Operational Status</div>',
                unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    with s1: st.metric("Centers Monitored", len(df_filtered))
    with s2: st.metric("Total Beds", int(df_filtered["Total Beds"].sum()))
    with s3: st.metric("Total OPD Today", int(df_filtered["Today's OPD"].sum()))
    with s4: st.metric("Functional Labs", int(df_filtered["Lab Functional"].sum()))

    st.markdown("<br>", unsafe_allow_html=True)

    def color_attendance(val):
        if val < 60: return "background-color:#2d1515; color:#fca5a5"
        if val < 80: return "background-color:#2d2200; color:#fcd34d"
        return "background-color:#071a0e; color:#86efac"

    def color_occupancy(val):
        if val >= 85: return "background-color:#2d1515; color:#fca5a5"
        if val >= 65: return "background-color:#2d2200; color:#fcd34d"
        return "background-color:#071a0e; color:#86efac"

    display_cols = [
        "Center", "Type", "District", "Today's OPD", "Today's IPD",
        "Occupied Beds", "Total Beds", "Bed Occupancy (%)",
        "Doctors Present", "Total Doctors", "Doctor Attendance (%)",
        "Ambulance Available", "Lab Functional",
    ]

    styled = (
        df_filtered[display_cols]
        .style
        .applymap(color_attendance, subset=["Doctor Attendance (%)"])
        .applymap(color_occupancy,  subset=["Bed Occupancy (%)"])
        .set_properties(**{"background-color": "#0f172a", "color": "#e2e8f0",
                           "border": "1px solid #334155"})
        .set_table_styles([{"selector": "th", "props": [
            ("background-color", "#1e293b"), ("color", "#94a3b8"),
            ("font-size", "11px"), ("text-transform", "uppercase"),
        ]}])
        .format({"Bed Occupancy (%)": "{:.1f}%", "Doctor Attendance (%)": "{:.1f}%"})
    )
    st.dataframe(styled, use_container_width=True, height=420)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="section-header">🔵 OPD vs Bed Occupancy</div>',
                    unsafe_allow_html=True)
        fig_sc = px.scatter(
            df_filtered, x="Today's OPD", y="Bed Occupancy (%)",
            color="Type", size="Total Beds", hover_name="Center",
            color_discrete_map={"PHC": "#3b82f6", "CHC": "#a855f7"}, size_max=30,
        )
        fig_sc.add_hline(y=80, line_dash="dash", line_color="#ef4444",
                         annotation_text="Critical", annotation_font_color="#ef4444")
        fig_sc.update_layout(
            **CHART_BASE,
            xaxis=dict(**AXIS_STYLE), yaxis=dict(**AXIS_STYLE),
            legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8")),
            height=320,
        )
        st.plotly_chart(fig_sc, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header">📊 IPD Admissions by Center</div>',
                    unsafe_allow_html=True)
        df_ipd = df_filtered.sort_values("Today's IPD", ascending=False)
        fig_ipd = go.Figure(go.Bar(
            x=df_ipd["Center"], y=df_ipd["Today's IPD"],
            marker=dict(color=df_ipd["Today's IPD"], colorscale="Blues", showscale=False),
            text=df_ipd["Today's IPD"], textposition="outside",
            textfont=dict(color="#e2e8f0", size=10),
        ))
        fig_ipd.update_layout(
            **CHART_BASE,
            xaxis=dict(showgrid=False, color="#64748b", tickangle=-35, tickfont=dict(size=9)),
            yaxis=dict(**AXIS_STYLE), height=320,
        )
        st.plotly_chart(fig_ipd, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: TEST KITS & MEDICINES
# ═══════════════════════════════════════════════════════════════
elif page == "🧪 Test Kits & Medicines":

    tab1, tab2 = st.tabs(["🧪 Test Kits", "💊 Medicines"])

    # ── TEST KITS ───────────────────────────────────────────────
    with tab1:
        k1, k2, k3 = st.columns(3)
        with k1: st.metric("Critical Stockouts", int((df_kits["Status"] == "Critical").sum()))
        with k2: st.metric("Low Stock Items",    int((df_kits["Status"] == "Low").sum()))
        with k3: st.metric("Adequate Items",     int((df_kits["Status"] == "Adequate").sum()))

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns([2, 3])

        with c1:
            st.markdown('<div class="section-header">📦 Avg Stock % by Kit Type</div>',
                        unsafe_allow_html=True)
            kit_avg = df_kits.groupby("Kit")["Stock (%)"].mean().sort_values()
            fig_kbar = go.Figure(go.Bar(
                y=kit_avg.index, x=kit_avg.values, orientation="h",
                marker_color=["#ef4444" if v <= 20 else ("#f59e0b" if v <= 40 else "#22c55e")
                              for v in kit_avg.values],
                text=[f"{v:.1f}%" for v in kit_avg.values],
                textposition="outside", textfont=dict(color="#e2e8f0", size=11),
            ))
            fig_kbar.add_vline(x=20, line_dash="dash", line_color="#ef4444")
            fig_kbar.update_layout(
                **CHART_BASE,
                xaxis=dict(**AXIS_STYLE, range=[0, 115], ticksuffix="%"),
                yaxis=dict(showgrid=False, color="#94a3b8"), height=280,
            )
            st.plotly_chart(fig_kbar, use_container_width=True)

        with c2:
            st.markdown('<div class="section-header">🗺️ Kit Stock Heatmap</div>',
                        unsafe_allow_html=True)
            pivot = df_kits.pivot_table(index="Center", columns="Kit",
                                        values="Stock (%)", aggfunc="mean")
            fig_heat = px.imshow(
                pivot,
                color_continuous_scale=["#7f1d1d", "#f59e0b", "#14532d"],
                zmin=0, zmax=100, text_auto=".0f",
            )
            fig_heat.update_layout(
                **CHART_BASE,
                coloraxis_colorbar=dict(tickfont=dict(color="#94a3b8")),
                xaxis=dict(tickangle=-30, color="#64748b"),
                yaxis=dict(color="#94a3b8", tickfont=dict(size=9)), height=280,
            )
            st.plotly_chart(fig_heat, use_container_width=True)

        st.markdown('<div class="section-header">🚨 Critical & Low Stock Items</div>',
                    unsafe_allow_html=True)
        df_crit = df_kits[df_kits["Status"].isin(["Critical", "Low"])].sort_values("Stock (%)")
        st.dataframe(df_crit[["Center", "Kit", "Stock", "Max Capacity", "Stock (%)", "Status"]],
                     use_container_width=True, height=300, hide_index=True)

    # ── MEDICINES ───────────────────────────────────────────────
    with tab2:
        m1, m2, m3 = st.columns(3)
        with m1: st.metric("Critical", int((df_meds["Status"] == "Critical").sum()))
        with m2: st.metric("Low Stock", int((df_meds["Status"] == "Low").sum()))
        with m3: st.metric("Adequate", int((df_meds["Status"] == "Adequate").sum()))

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns([2, 3])

        with c1:
            st.markdown('<div class="section-header">💊 Medicine Stock Levels</div>',
                        unsafe_allow_html=True)
            med_avg = df_meds.groupby("Medicine")["Stock (%)"].mean().sort_values()
            fig_mbar = go.Figure(go.Bar(
                y=med_avg.index, x=med_avg.values, orientation="h",
                marker_color=["#ef4444" if v <= 15 else ("#f59e0b" if v <= 35 else "#22c55e")
                              for v in med_avg.values],
                text=[f"{v:.1f}%" for v in med_avg.values],
                textposition="outside", textfont=dict(color="#e2e8f0", size=11),
            ))
            fig_mbar.update_layout(
                **CHART_BASE,
                xaxis=dict(**AXIS_STYLE, range=[0, 115], ticksuffix="%"),
                yaxis=dict(showgrid=False, color="#94a3b8"), height=280,
            )
            st.plotly_chart(fig_mbar, use_container_width=True)

        with c2:
            st.markdown('<div class="section-header">⏳ Days of Stock Remaining</div>',
                        unsafe_allow_html=True)
            med_days = df_meds.groupby(["Medicine", "Status"])["Days Remaining"].mean().reset_index()
            fig_days = px.bar(
                med_days, x="Medicine", y="Days Remaining", color="Status",
                color_discrete_map={"Critical": "#ef4444", "Low": "#f59e0b", "Adequate": "#22c55e"},
                barmode="group",
            )
            fig_days.add_hline(y=7, line_dash="dash", line_color="#ef4444",
                               annotation_text="7-day threshold")
            fig_days.update_layout(
                **CHART_BASE,
                xaxis=dict(showgrid=False, color="#64748b", tickangle=-30, tickfont=dict(size=10)),
                yaxis=dict(**AXIS_STYLE),
                legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8")),
                height=280,
            )
            st.plotly_chart(fig_days, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: FORECASTS
# ═══════════════════════════════════════════════════════════════
elif page == "📈 Forecasts":

    st.markdown('<div class="section-header">📈 AI-Powered OPD Footfall Forecast</div>',
                unsafe_allow_html=True)

    col_sel, col_days = st.columns([3, 1])
    with col_sel:
        selected_center = st.selectbox("Select Health Center",
                                       PHC_NAMES + CHC_NAMES, index=0)
    with col_days:
        forecast_days = st.selectbox("Horizon (days)", [7, 14, 21, 30], index=1)

    df_fc = generate_forecast(selected_center, days_ahead=forecast_days)
    hist  = df_footfall[df_footfall["Center"] == selected_center]

    fig_fc = go.Figure()
    if not hist.empty:
        fig_fc.add_trace(go.Scatter(
            x=hist["Date"], y=hist["OPD Count"], name="Historical OPD",
            line=dict(color="#3b82f6", width=2), mode="lines+markers",
            marker=dict(size=4),
        ))

    # Confidence band (filled area)
    x_band = pd.concat([df_fc["Date"], df_fc["Date"][::-1]])
    y_band = pd.concat([df_fc["Upper Bound"], df_fc["Lower Bound"][::-1]])
    fig_fc.add_trace(go.Scatter(
        x=x_band, y=y_band, fill="toself",
        fillcolor="rgba(168,85,247,0.15)",
        line=dict(color="rgba(0,0,0,0)"), name="Confidence Band",
    ))
    fig_fc.add_trace(go.Scatter(
        x=df_fc["Date"], y=df_fc["Forecast"], name="Forecast",
        line=dict(color="#a855f7", width=2.5, dash="dot"),
        mode="lines+markers", marker=dict(size=5, symbol="diamond"),
    ))
    fig_fc.add_vline(
        x=datetime.today().timestamp() * 1000,
        line_dash="dash", line_color="#64748b",
        annotation_text="Today", annotation_font_color="#64748b",
    )
    fig_fc.update_layout(
        **CHART_BASE,
        xaxis=dict(**AXIS_STYLE), yaxis=dict(**AXIS_STYLE, title="Daily OPD Count"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8")),
        height=380,
    )
    st.plotly_chart(fig_fc, use_container_width=True)

    c_t, c_i = st.columns([3, 2])
    with c_t:
        st.markdown('<div class="section-header">📅 Forecast Table</div>',
                    unsafe_allow_html=True)
        st.dataframe(
            df_fc.assign(Date=df_fc["Date"].dt.strftime("%d %b %Y")),
            use_container_width=True, hide_index=True, height=300,
        )

    with c_i:
        st.markdown('<div class="section-header">💡 Forecast Insights</div>',
                    unsafe_allow_html=True)
        peak_day = df_fc.loc[df_fc["Forecast"].idxmax()]
        low_day  = df_fc.loc[df_fc["Forecast"].idxmin()]
        avg_fc   = int(df_fc["Forecast"].mean())
        st.markdown(f"""
        <div class="alert-info">
            <div class="alert-title">📈 Peak Expected</div>
            <div class="alert-body">
                <strong>{peak_day['Date'].strftime('%d %b')}</strong> — {int(peak_day['Forecast'])} patients<br>
                Ensure full staff deployment on this day.
            </div>
        </div>
        <div class="alert-warning">
            <div class="alert-title">📉 Low Traffic Period</div>
            <div class="alert-body">
                <strong>{low_day['Date'].strftime('%d %b')}</strong> — {int(low_day['Forecast'])} patients<br>
                Consider scheduled maintenance or training sessions.
            </div>
        </div>
        <div class="alert-success">
            <div class="alert-title">📊 Average Daily OPD</div>
            <div class="alert-body">
                Forecast average: <strong>{avg_fc} patients/day</strong><br>
                Plan consumables and staffing accordingly.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Multi-center forecast heatmap
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">🌡️ Forecasted Patient Load — All Centers (Next 14 Days)</div>',
                unsafe_allow_html=True)
    sample_centers = PHC_NAMES[:6] + CHC_NAMES[:4]
    future_dates   = pd.date_range(start=datetime.today() + timedelta(1), periods=14)
    fc_matrix = {c: generate_forecast(c, 14)["Forecast"].values for c in sample_centers}
    df_fc_heat = pd.DataFrame(fc_matrix, index=future_dates.strftime("%d %b")).T

    fig_fch = px.imshow(
        df_fc_heat,
        color_continuous_scale=["#071a0e", "#22c55e", "#f59e0b", "#ef4444"],
        text_auto=True,
    )
    fig_fch.update_layout(
        **CHART_BASE,
        coloraxis_colorbar=dict(tickfont=dict(color="#94a3b8")),
        xaxis=dict(tickangle=-35, color="#64748b"),
        yaxis=dict(color="#94a3b8", tickfont=dict(size=9)), height=350,
    )
    st.plotly_chart(fig_fch, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: AI ALERTS
# ═══════════════════════════════════════════════════════════════
elif page == "🤖 AI Alerts":

    st.markdown(f"""
    <div style='background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
                border: 1px solid #4c1d95; border-radius: 16px;
                padding: 20px 28px; margin-bottom: 20px;'>
        <div style='display:flex; align-items:center; gap:14px;'>
            <div style='font-size:2.2rem;'>🤖</div>
            <div>
                <div style='color:#e2e8f0; font-size:1.2rem; font-weight:700;'>
                    HealthSync AI Alert Engine
                </div>
                <div style='color:#94a3b8; font-size:0.82rem; margin-top:3px;'>
                    Real-time anomaly detection · Predictive stock-out warnings · Resource redistribution
                </div>
            </div>
            <div style='margin-left:auto; text-align:right;'>
                <div style='color:#a855f7; font-size:0.78rem; font-weight:600;'>MODEL ACTIVE</div>
                <div style='color:#64748b; font-size:0.72rem;'>{datetime.now().strftime('%H:%M:%S')}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    sev_counts = {}
    for a in alerts:
        sev_counts[a["severity"]] = sev_counts.get(a["severity"], 0) + 1

    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.markdown(f"""
        <div class="kpi-card red">
            <div class="kpi-icon">🚨</div>
            <div class="kpi-label">Critical Alerts</div>
            <div class="kpi-value">{sev_counts.get('critical',0)}</div>
            <div class="kpi-delta" style="color:#fca5a5;">Immediate action needed</div>
        </div>""", unsafe_allow_html=True)
    with p2:
        st.markdown(f"""
        <div class="kpi-card amber">
            <div class="kpi-icon">⚠️</div>
            <div class="kpi-label">Warnings</div>
            <div class="kpi-value">{sev_counts.get('warning',0)}</div>
            <div class="kpi-delta" style="color:#fcd34d;">Action within 24 hrs</div>
        </div>""", unsafe_allow_html=True)
    with p3:
        st.markdown(f"""
        <div class="kpi-card blue">
            <div class="kpi-icon">ℹ️</div>
            <div class="kpi-label">Info Alerts</div>
            <div class="kpi-value">{sev_counts.get('info',0)}</div>
            <div class="kpi-delta" style="color:#93c5fd;">Monitor and track</div>
        </div>""", unsafe_allow_html=True)
    with p4:
        st.markdown(f"""
        <div class="kpi-card green">
            <div class="kpi-icon">✅</div>
            <div class="kpi-label">Opportunities</div>
            <div class="kpi-value">{sev_counts.get('success',0)}</div>
            <div class="kpi-delta" style="color:#86efac;">Surplus capacity available</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    sev_filter = st.multiselect(
        "Filter by severity",
        ["critical", "warning", "info", "success"],
        default=["critical", "warning", "info", "success"],
        format_func=lambda x: {
            "critical": "🚨 Critical", "warning": "⚠️ Warning",
            "info": "ℹ️ Info", "success": "✅ Opportunity",
        }[x],
    )

    shown = [a for a in alerts if a["severity"] in sev_filter]
    al1, al2 = st.columns(2)
    for i, alert in enumerate(shown):
        col = al1 if i % 2 == 0 else al2
        sev = alert["severity"]
        badge_cls = ("badge-critical" if sev == "critical"
                     else "badge-warning" if sev == "warning"
                     else "badge-info" if sev == "info"
                     else "badge-good")
        with col:
            st.markdown(f"""
            <div class="alert-{sev}">
                <div class="alert-title">{alert['icon']} {alert['title']}</div>
                <div class="alert-body">{alert['body']}</div>
                <div style="margin-top:10px;">
                    <span class="badge {badge_cls}">Suggested: {alert['action']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # ── Sankey: Resource Redistribution ─────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">🔄 AI-Suggested Resource Redistribution</div>',
                unsafe_allow_html=True)

    overloaded = df_centers[df_centers["Bed Occupancy (%)"] >= 80]["Center"].tolist()[:3]
    surplus    = df_centers[df_centers["Bed Occupancy (%)"] < 55]["Center"].tolist()[:3]
    kits_low   = df_kits[df_kits["Status"] == "Critical"]["Center"].unique()[:3].tolist()
    kits_ok    = df_kits[df_kits["Status"] == "Adequate"]["Center"].unique()[:3].tolist()

    all_nodes = list(dict.fromkeys(surplus + overloaded + kits_ok + kits_low))
    node_idx  = {n: i for i, n in enumerate(all_nodes)}

    source, target, value, link_label = [], [], [], []
    for s in surplus:
        for o in overloaded:
            if s in node_idx and o in node_idx and s != o:
                source.append(node_idx[s]); target.append(node_idx[o])
                value.append(random.randint(2, 6)); link_label.append("patient")
    for ks in kits_ok[:2]:
        for kl in kits_low[:2]:
            if ks in node_idx and kl in node_idx and ks != kl:
                source.append(node_idx[ks]); target.append(node_idx[kl])
                value.append(random.randint(20, 50)); link_label.append("kit")

    if source:
        fig_sankey = go.Figure(go.Sankey(
            node=dict(
                pad=20, thickness=18,
                label=all_nodes,
                color=["#3b82f6" if n in surplus or n in kits_ok else "#ef4444"
                       for n in all_nodes],
                line=dict(color="#334155", width=1),
            ),
            link=dict(
                source=source, target=target, value=value,
                color=["rgba(59,130,246,0.35)" if lv == "patient"
                       else "rgba(168,85,247,0.35)" for lv in link_label],
            ),
        ))
        fig_sankey.update_layout(
            **{k: v for k, v in CHART_BASE.items() if k != "margin"},
            margin=dict(l=10, r=10, t=10, b=10), height=300,
        )
        st.plotly_chart(fig_sankey, use_container_width=True)
    else:
        st.info("No redistribution flows to display with current filters.")

    # ── Stock-Out Prediction Timeline ────────────────────────────
    st.markdown('<div class="section-header">⏳ Predicted Stock-Out Timeline</div>',
                unsafe_allow_html=True)

    low_items = df_kits[df_kits["Status"].isin(["Critical", "Low"])]
    sample_n  = min(12, len(low_items))
    if sample_n > 0:
        so_sample = low_items.sample(sample_n, random_state=42)
        stockout_data = []
        rng_so = random.Random(88)
        for _, row in so_sample.iterrows():
            d = rng_so.randint(1, 14)
            stockout_data.append({
                "Center + Kit": f"{row['Center'][:14]}… · {row['Kit'][:16]}",
                "Stock (%)": row["Stock (%)"],
                "Days to Stock-Out": d,
            })
        df_so = pd.DataFrame(stockout_data).sort_values("Days to Stock-Out")
        fig_so = go.Figure(go.Bar(
            y=df_so["Center + Kit"], x=df_so["Days to Stock-Out"],
            orientation="h",
            marker_color=["#ef4444" if d <= 3 else ("#f59e0b" if d <= 7 else "#22c55e")
                          for d in df_so["Days to Stock-Out"]],
            text=[f"{d}d" for d in df_so["Days to Stock-Out"]],
            textposition="outside", textfont=dict(color="#e2e8f0", size=11),
        ))
        fig_so.add_vline(x=3, line_dash="dash", line_color="#ef4444",
                         annotation_text="Emergency Zone", annotation_font_color="#ef4444")
        fig_so.add_vline(x=7, line_dash="dash", line_color="#f59e0b",
                         annotation_text="Warning Zone", annotation_font_color="#f59e0b")
        fig_so.update_layout(
            **CHART_BASE,
            xaxis=dict(**AXIS_STYLE, title="Days Until Stock-Out"),
            yaxis=dict(showgrid=False, color="#94a3b8", tickfont=dict(size=9)),
            height=380,
        )
        st.plotly_chart(fig_so, use_container_width=True)
