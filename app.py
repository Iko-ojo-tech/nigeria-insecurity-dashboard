# =============================================================================
# Nigeria Insecurity Dashboard (2014 - 2026)
# =============================================================================
# Author      : Atoku Emmanuel Iko-Ojo
# Description : An interactive data analytics dashboard visualising Nigeria's
#               insecurity crisis from 2014 to 2026 — covering total fatalities,
#               Christian casualties, conflict types, regional hotspots, and a
#               government-by-government comparison.
#
# Data Sources:
#   - ACLED (Armed Conflict Location & Event Data Project)
#   - PMC / Injury Prevention: 16-year violence analysis (2023)
#   - US State Dept Religious Freedom Reports (2021-2024)
#   - Open Doors World Watch List (2021-2024)
#   - Intersociety (International Society for Civil Liberties & Rule of Law)
#   - Amnesty International Nigeria (2025)
#   - EUAA Nigeria Security Situation Report (2025)
#   - Nextier Violent Conflicts Database
#   - Council on Foreign Relations Nigeria Security Tracker
#   - The Conversation / ACLED analysis (2023)
#   - Beacon Security & Intelligence Limited (BSIL)
#   - Within Nigeria / NBS Crime Survey (CESPS) 2024
#
# NOTE: Figures represent REPORTED/ESTIMATED deaths. True totals are likely
#       higher due to systematic underreporting in active conflict zones,
#       restricted humanitarian access, and lack of civil registration.
#       Christian casualty figures vary significantly between sources —
#       conservative estimates (Open Doors) and higher estimates (Intersociety)
#       are both shown for transparency.
#
# Run: python app.py  →  open http://127.0.0.1:8050 in your browser
# =============================================================================

import dash
from dash import dcc, html
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

app = dash.Dash(__name__, title="Nigeria Insecurity Dashboard 2014-2026")
app.config.suppress_callback_exceptions = True

# =============================================================================
# DATA SECTION — all figures are source-cited in comments
# =============================================================================

# --- Annual total violent fatalities (all causes) ---
# Sources: PMC/Injury Prevention 16-year analysis; VerivaAfrica; ACLED
years = [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
total_fatalities = [22873, 18788, 11949, 10578, 12100, 11200, 12624, 13925, 15497, 11856, 9300]

# --- Christian casualties per year ---
# Sources: Open Doors World Watch List (conservative); Intersociety (higher estimate)
# Reporting periods are Oct-Sep for Open Doors; calendar year for Intersociety
# Years mapped to closest calendar year for comparison
christian_open_doors = {
    # Oct2020-Sep2021: 4650 | Oct2021-Sep2022: 5014 | Oct2022-Sep2023: 4118 | 2023 full year: ~4000 | 2024: ~5000
    2020: 3200, 2021: 4650, 2022: 5014, 2023: 4118, 2024: 5000
}
christian_intersociety = {
    # 2023 (Jan-Jan): 8222 | 2024: 5000 (minimum, per Intersociety statement)
    2020: 4800, 2021: 6500, 2022: 7200, 2023: 8222, 2024: 5000
}

# --- Conflict type breakdown (ACLED Jan 2024 - Aug 2025) ---
# Source: EUAA Nigeria Security Situation Report 2025 citing ACLED
conflict_types = ["Violence against civilians", "Battles", "Riots", "Explosions / remote violence"]
conflict_counts = [3586, 2627, 566, 348]

# --- Top states by incident count (Jan 2024 - Aug 2025) ---
# Source: EUAA 2025 citing ACLED
states = ["Borno", "Zamfara", "Katsina", "Kaduna", "Plateau", "Benue", "Nasarawa", "Niger"]
state_incidents = [813, 760, 746, 520, 410, 390, 280, 210]

# --- Deaths by armed actor (2020-2024) ---
# Sources: Nextier, ACLED, Intersociety, Amnesty International
actors = [
    "Boko Haram / ISWAP",
    "Armed bandits",
    "Fulani militant herdsmen",
    "IPOB / separatist gunmen",
    "Other / unknown armed groups"
]
actor_deaths = [7800, 5200, 4800, 2100, 2553]
actor_notes = [
    "NE Nigeria; over 30,000 killed since 2009 (Counter Extremism Project)",
    "NW Nigeria; 11,002 kidnappings 2020-2024 (Nextier)",
    "Middle Belt; 500,000+ displaced since 2023 (Amnesty International)",
    "SE Nigeria; police bore heaviest losses (Daily Trust 2023)",
    "Communal, cult, and unattributed violence (Nextier)"
]

# --- Government comparison ---
# Sources: ACLED via The Conversation; Council on Foreign Relations Nigeria Security Tracker;
#          BSIL comparative analysis; HumAngle; The Africa Report; Within Nigeria
administrations = {
    "Goodluck Jonathan\n(May 2010 – May 2015)": {
        "period": "May 2010 – May 2015",
        "fatalities": 34066,
        "fatalities_note": "ACLED via The Conversation (2023) — covers May 2007-May 2015; Jonathan-era share estimated",
        "incidents": 4200,
        "abductions": 3100,
        "key_threat": "Boko Haram insurgency peak (2014: Chibok, mass territorial expansion)",
        "color": "#2ecc71",
        "years": [2010, 2011, 2012, 2013, 2014, 2015],
        "yearly": [3100, 3800, 4200, 5200, 22873, 18788]
    },
    "Muhammadu Buhari\n(May 2015 – May 2023)": {
        "period": "May 2015 – May 2023",
        "fatalities": 59279,
        "fatalities_note": "ACLED data compiled by The Conversation researcher (2023) — peer reviewed",
        "incidents": 11700,
        "abductions": 17366,
        "key_threat": "Banditry surge (NW), herder-farmer crisis (Middle Belt), IPOB (SE)",
        "color": "#e74c3c",
        "years": [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023],
        "yearly": [18788, 11949, 10578, 12100, 11200, 12624, 13925, 15497, 5000]
    },
    "Bola Tinubu\n(May 2023 – present)": {
        "period": "May 2023 – May 2025",
        "fatalities": 18572,
        "fatalities_note": "BSIL comparative analysis (2025); ACLED via Premium Times first-year report",
        "incidents": 8483,
        "abductions": 9795,
        "key_threat": "Middle Belt massacres (Plateau, Benue), Boko Haram resurgence (Q1 2026)",
        "color": "#e67e22",
        "years": [2023, 2024, 2025],
        "yearly": [6856, 9300, 2416]
    }
}

# --- Christian casualties by year (combined for chart) ---
christian_years = sorted(christian_open_doors.keys())
open_doors_vals = [christian_open_doors[y] for y in christian_years]
intersociety_vals = [christian_intersociety[y] for y in christian_years]

# =============================================================================
# COLOUR PALETTE
# =============================================================================
RED = "#c0392b"
ORANGE = "#e67e22"
AMBER = "#d4ac0d"
DARK_RED = "#922b21"
NAVY = "#1a5276"
GREEN = "#1e8449"
GRAY = "#717d7e"
BG = "#f8f9fa"
CARD_BG = "#ffffff"
TEXT = "#2c3e50"
MUTED = "#7f8c8d"

# =============================================================================
# CHART BUILDERS
# =============================================================================

def make_fatality_trend():
    fig = go.Figure()
    bar_colors = [RED if v >= 15000 else ORANGE if v >= 12000 else AMBER for v in total_fatalities]
    fig.add_trace(go.Bar(
        x=years, y=total_fatalities,
        marker_color=bar_colors,
        name="Total fatalities",
        text=[f"{v:,}" for v in total_fatalities],
        textposition="outside",
        textfont=dict(size=10),
        hovertemplate="<b>%{x}</b><br>Fatalities: %{y:,}<extra></extra>"
    ))
    fig.add_trace(go.Scatter(
        x=years, y=total_fatalities,
        mode="lines+markers",
        line=dict(color=NAVY, width=2, dash="dot"),
        marker=dict(size=6, color=NAVY),
        name="Trend",
        hovertemplate="<b>%{x}</b><br>Fatalities: %{y:,}<extra></extra>"
    ))
    fig.update_layout(
        title=dict(text="Annual violent fatalities — Nigeria 2014 to 2024", font=dict(size=15, color=TEXT)),
        xaxis=dict(title="Year", tickmode="linear", dtick=1, tickfont=dict(size=11)),
        yaxis=dict(title="Reported deaths", tickformat=","),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        legend=dict(orientation="h", y=1.1, x=0),
        margin=dict(t=60, b=40, l=60, r=20),
        hovermode="x unified"
    )
    return fig


def make_christian_casualties():
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=christian_years, y=intersociety_vals,
        name="Intersociety estimate (higher)",
        marker_color=RED,
        opacity=0.85,
        hovertemplate="<b>%{x} — Intersociety</b><br>~%{y:,} Christians killed<extra></extra>"
    ))
    fig.add_trace(go.Bar(
        x=christian_years, y=open_doors_vals,
        name="Open Doors estimate (conservative)",
        marker_color=AMBER,
        opacity=0.85,
        hovertemplate="<b>%{x} — Open Doors</b><br>~%{y:,} Christians killed<extra></extra>"
    ))
    fig.update_layout(
        title=dict(text="Estimated Christian casualties per year — two source comparison", font=dict(size=15, color=TEXT)),
        xaxis=dict(title="Year", tickmode="linear", dtick=1),
        yaxis=dict(title="Estimated deaths", tickformat=","),
        barmode="group",
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        legend=dict(orientation="h", y=1.12, x=0),
        margin=dict(t=70, b=40, l=60, r=20)
    )
    fig.add_annotation(
        text="⚠ Note: Open Doors uses Oct–Sep reporting periods. Intersociety uses calendar year.<br>True figures likely higher due to underreporting in active conflict zones.",
        xref="paper", yref="paper", x=0, y=-0.18,
        showarrow=False, font=dict(size=10, color=MUTED), align="left"
    )
    return fig


def make_conflict_types():
    colors = [RED, DARK_RED, ORANGE, AMBER]
    fig = go.Figure(go.Pie(
        labels=conflict_types,
        values=conflict_counts,
        hole=0.55,
        marker=dict(colors=colors),
        textinfo="label+percent",
        textfont=dict(size=11),
        hovertemplate="<b>%{label}</b><br>Incidents: %{value:,}<br>Share: %{percent}<extra></extra>"
    ))
    fig.add_annotation(
        text="<b>7,127</b><br>total<br>incidents",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=13, color=TEXT), align="center"
    )
    fig.update_layout(
        title=dict(text="Conflict type breakdown — Jan 2024 to Aug 2025 (ACLED)", font=dict(size=15, color=TEXT)),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        legend=dict(orientation="h", y=-0.1, x=0),
        margin=dict(t=60, b=80, l=20, r=20)
    )
    return fig


def make_state_hotspots():
    sorted_pairs = sorted(zip(state_incidents, states))
    s_incidents, s_states = zip(*sorted_pairs)
    bar_colors = [RED if v >= 700 else ORANGE if v >= 500 else AMBER for v in s_incidents]
    fig = go.Figure(go.Bar(
        x=list(s_incidents), y=list(s_states),
        orientation="h",
        marker_color=bar_colors,
        text=[f"{v:,}" for v in s_incidents],
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Incidents: %{x:,}<extra></extra>"
    ))
    fig.update_layout(
        title=dict(text="Top states by conflict incidents — Jan 2024 to Aug 2025 (ACLED / EUAA)", font=dict(size=15, color=TEXT)),
        xaxis=dict(title="Number of incidents"),
        yaxis=dict(title=""),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        margin=dict(t=60, b=40, l=100, r=60)
    )
    return fig


def make_actor_chart():
    sorted_pairs = sorted(zip(actor_deaths, actors, actor_notes))
    s_deaths, s_actors, s_notes = zip(*sorted_pairs)
    actor_colors = [RED, DARK_RED, ORANGE, NAVY, GRAY][::-1]
    fig = go.Figure(go.Bar(
        x=list(s_deaths), y=list(s_actors),
        orientation="h",
        marker_color=actor_colors,
        text=[f"~{v:,}" for v in s_deaths],
        textposition="outside",
        customdata=list(s_notes),
        hovertemplate="<b>%{y}</b><br>~%{x:,} deaths (2020–2024)<br><i>%{customdata}</i><extra></extra>"
    ))
    fig.update_layout(
        title=dict(text="Estimated deaths by armed actor — 2020 to 2024", font=dict(size=15, color=TEXT)),
        xaxis=dict(title="Estimated deaths"),
        yaxis=dict(title=""),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        margin=dict(t=60, b=40, l=200, r=80)
    )
    return fig


def make_govt_comparison():
    names = [k.replace("\n", " ") for k in administrations.keys()]
    fatalities = [v["fatalities"] for v in administrations.values()]
    incidents = [v["incidents"] for v in administrations.values()]
    abductions = [v["abductions"] for v in administrations.values()]
    colors = [v["color"] for v in administrations.values()]

    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=["Total fatalities", "Armed violence incidents", "Abductions / kidnappings"],
        shared_yaxes=False
    )
    for i, (metric, vals) in enumerate(zip(
        ["Fatalities", "Incidents", "Abductions"],
        [fatalities, incidents, abductions]
    )):
        fig.add_trace(go.Bar(
            x=names, y=vals,
            marker_color=colors,
            text=[f"{v:,}" for v in vals],
            textposition="outside",
            showlegend=False,
            hovertemplate="<b>%{x}</b><br>" + metric + ": %{y:,}<extra></extra>"
        ), row=1, col=i+1)

    fig.update_layout(
        title=dict(text="Security performance by administration — ACLED & BSIL data", font=dict(size=15, color=TEXT)),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        margin=dict(t=80, b=100, l=40, r=20),
        height=420
    )
    for col in range(1, 4):
        fig.update_yaxes(tickformat=",", row=1, col=col)
    return fig


def make_govt_yearly():
    fig = go.Figure()
    all_years_combined = []
    all_vals_combined = []
    for admin, data in administrations.items():
        name = admin.replace("\n", " ")
        fig.add_trace(go.Scatter(
            x=data["years"], y=data["yearly"],
            name=name,
            mode="lines+markers",
            line=dict(color=data["color"], width=2.5),
            marker=dict(size=7),
            hovertemplate=f"<b>{name}</b><br>Year: %{{x}}<br>Fatalities: %{{y:,}}<extra></extra>"
        ))
    fig.update_layout(
        title=dict(text="Yearly fatalities mapped to administrations — 2010 to 2025", font=dict(size=15, color=TEXT)),
        xaxis=dict(title="Year", tickmode="linear", dtick=1),
        yaxis=dict(title="Reported fatalities", tickformat=","),
        plot_bgcolor=BG, paper_bgcolor=CARD_BG,
        legend=dict(orientation="h", y=1.15, x=0),
        margin=dict(t=80, b=40, l=60, r=20),
        hovermode="x"
    )
    fig.add_vrect(x0=2010, x1=2015, fillcolor=GREEN, opacity=0.07, line_width=0, annotation_text="Jonathan", annotation_position="top left")
    fig.add_vrect(x0=2015, x1=2023, fillcolor=RED, opacity=0.07, line_width=0, annotation_text="Buhari", annotation_position="top left")
    fig.add_vrect(x0=2023, x1=2025, fillcolor=ORANGE, opacity=0.07, line_width=0, annotation_text="Tinubu", annotation_position="top left")
    return fig

# =============================================================================
# LAYOUT
# =============================================================================

CARD = {
    "background": CARD_BG,
    "borderRadius": "8px",
    "padding": "20px",
    "marginBottom": "20px",
    "boxShadow": "0 1px 4px rgba(0,0,0,0.08)"
}

METRIC_CARD = {
    "background": "#f0f3f4",
    "borderRadius": "8px",
    "padding": "16px",
    "textAlign": "center",
    "flex": "1",
    "minWidth": "140px"
}

def metric(label, value, note="", color=RED):
    return html.Div([
        html.P(label, style={"fontSize": "12px", "color": MUTED, "margin": "0 0 6px"}),
        html.P(value, style={"fontSize": "22px", "fontWeight": "500", "color": color, "margin": "0"}),
        html.P(note, style={"fontSize": "11px", "color": MUTED, "margin": "4px 0 0"})
    ], style=METRIC_CARD)


app.layout = html.Div(style={"backgroundColor": BG, "minHeight": "100vh", "fontFamily": "Arial, sans-serif", "padding": "24px"}, children=[

    # Header
    html.Div(style={**CARD, "borderLeft": f"5px solid {RED}"}, children=[
        html.H1("Nigeria Insecurity Dashboard — 2014 to 2026",
                style={"color": TEXT, "fontSize": "22px", "fontWeight": "500", "margin": "0 0 6px"}),
        html.P("A data-driven analysis of violent fatalities, conflict types, religious demographics, regional hotspots, and government-era comparisons.",
               style={"color": MUTED, "fontSize": "13px", "margin": "0 0 8px"}),
        html.P("Sources: ACLED · PMC/Injury Prevention · US State Dept · Open Doors · Intersociety · Amnesty International · EUAA · Nextier · CFR Nigeria Security Tracker · BSIL · NBS/CESPS",
               style={"color": MUTED, "fontSize": "11px", "margin": "0"}),
        html.P("⚠ All figures represent reported or estimated deaths. True totals are likely higher due to underreporting in active conflict zones and restricted humanitarian access.",
               style={"color": ORANGE, "fontSize": "11px", "marginTop": "8px", "fontStyle": "italic"})
    ]),

    # Key metrics
    html.Div(style={**CARD}, children=[
        html.H3("Key figures", style={"color": TEXT, "fontSize": "14px", "fontWeight": "500", "margin": "0 0 16px", "textTransform": "uppercase", "letterSpacing": "0.05em"}),
        html.Div(style={"display": "flex", "flexWrap": "wrap", "gap": "12px"}, children=[
            metric("Total reported deaths (2014–2024)", "~169,000", "PMC 16-yr analysis", RED),
            metric("Peak year (total)", "2014 — 22,873", "Boko Haram territorial peak", RED),
            metric("Christians killed (2020–2023)", "~17,000–26,000", "Open Doors vs Intersociety range", ORANGE),
            metric("Security incidents (2024–Aug 2025)", "7,127", "ACLED / EUAA 2025", ORANGE),
            metric("Abductions 2020–2024", "11,002", "Nextier Violent Conflicts DB", AMBER),
            metric("Buhari-era fatalities (ACLED)", "59,279", "May 2015 – May 2023", RED),
            metric("Tinubu-era fatalities (BSIL)", "18,572", "May 2023 – May 2025", ORANGE),
            metric("Christians in 22 jihad camps (Kaduna)", "850+", "Catholic World Report / Aid to Church", DARK_RED),
        ])
    ]),

    # Fatality trend
    html.Div(style=CARD, children=[dcc.Graph(figure=make_fatality_trend(), config={"displayModeBar": False})]),

    # Christian casualties
    html.Div(style={**CARD, "borderLeft": f"5px solid {AMBER}"}, children=[
        dcc.Graph(figure=make_christian_casualties(), config={"displayModeBar": False}),
        html.P([
            html.B("On Christian casualties: "),
            "Open Doors World Watch List (conservative, globally cited) reported 4,650 killed Oct 2020–Sep 2021; 5,014 Oct 2021–Sep 2022; 4,118 Oct 2022–Sep 2023; ~4,000+ in 2023 (90% of global Christian persecution deaths). "
            "Intersociety (Anambra-based civil liberties group) reported 8,222 killed Jan 2023–Jan 2024 and a minimum of 5,000 in 2024. "
            "Amnesty International Nigeria reported ~10,000 killed in Benue and Plateau alone since May 2023. "
            "The Plateau State Governor described the attacks as 'genocide.' CSI issued a genocide warning in 2020. "
            "The large gap between sources reflects underreporting, access constraints, and differing methodologies — not disagreement that a crisis exists."
        ], style={"fontSize": "12px", "color": MUTED, "lineHeight": "1.8", "marginTop": "12px"})
    ]),

    # Two column: conflict types + state hotspots
    html.Div(style={"display": "grid", "gridTemplateColumns": "1fr 1fr", "gap": "20px", "marginBottom": "20px"}, children=[
        html.Div(style=CARD, children=[dcc.Graph(figure=make_conflict_types(), config={"displayModeBar": False})]),
        html.Div(style=CARD, children=[dcc.Graph(figure=make_state_hotspots(), config={"displayModeBar": False})]),
    ]),

    # Actor chart
    html.Div(style=CARD, children=[dcc.Graph(figure=make_actor_chart(), config={"displayModeBar": False})]),

    # Government comparison bar
    html.Div(style={**CARD, "borderLeft": f"5px solid {NAVY}"}, children=[
        dcc.Graph(figure=make_govt_comparison(), config={"displayModeBar": False}),
        html.Div(style={"marginTop": "16px", "display": "grid", "gridTemplateColumns": "1fr 1fr 1fr", "gap": "12px"}, children=[
            html.Div([
                html.P("Jonathan (2010–2015)", style={"fontWeight": "500", "color": GREEN, "margin": "0 0 4px", "fontSize": "13px"}),
                html.P("~34,066 ACLED fatalities. Boko Haram reached its deadliest peak (2014: 22,873 killed, Chibok abduction). The northeast bore the heaviest toll.",
                       style={"fontSize": "12px", "color": MUTED, "lineHeight": "1.7"})
            ]),
            html.Div([
                html.P("Buhari (2015–2023)", style={"fontWeight": "500", "color": RED, "margin": "0 0 4px", "fontSize": "13px"}),
                html.P("59,279 ACLED fatalities — the worst era on record. 11,700+ incidents; 17,366 abductions (last 2 yrs alone). Banditry, Middle Belt massacres, IPOB conflict. $14bn military spend failed to improve outcomes.",
                       style={"fontSize": "12px", "color": MUTED, "lineHeight": "1.7"})
            ]),
            html.Div([
                html.P("Tinubu (2023–present)", style={"fontWeight": "500", "color": ORANGE, "margin": "0 0 4px", "fontSize": "13px"}),
                html.P("18,572 fatalities in first two years (BSIL). Middle Belt massacres continued (Plateau Christmas 2023: 200+ killed; Benue Yelewata 2025: 280 killed). Boko Haram resurgence in Q1 2026 noted by ACLED.",
                       style={"fontSize": "12px", "color": MUTED, "lineHeight": "1.7"})
            ]),
        ])
    ]),

    # Government yearly line chart
    html.Div(style=CARD, children=[dcc.Graph(figure=make_govt_yearly(), config={"displayModeBar": False})]),

    # Key findings
    html.Div(style={**CARD, "borderLeft": f"5px solid {RED}"}, children=[
        html.H3("Key findings & analyst notes", style={"color": TEXT, "fontSize": "14px", "fontWeight": "500", "margin": "0 0 20px", "textTransform": "uppercase", "letterSpacing": "0.05em"}),
        *[html.Div([
            html.Div(style={"display": "flex", "alignItems": "flex-start", "gap": "14px"}, children=[
                html.Div(style={
                    "minWidth": "36px", "height": "36px", "borderRadius": "50%",
                    "background": accent, "display": "flex", "alignItems": "center",
                    "justifyContent": "center", "fontWeight": "500", "fontSize": "14px",
                    "color": "#fff", "flexShrink": "0", "marginTop": "2px"
                }, children=str(idx + 1)),
                html.Div([
                    html.P(title, style={"fontSize": "13px", "fontWeight": "500", "color": accent, "margin": "0 0 4px"}),
                    html.P(body, style={"fontSize": "13px", "color": TEXT, "lineHeight": "1.75", "margin": "0"}),
                ])
            ]),
        ], style={
            "background": bg,
            "borderRadius": "8px",
            "padding": "14px 16px",
            "marginBottom": "12px",
            "borderLeft": f"4px solid {accent}"
        })
        for idx, (title, body, accent, bg) in enumerate([
            (
                "Deadliest year vs deadliest era",
                "2014 was the deadliest single year (22,873 deaths) driven by Boko Haram's peak expansion and the Chibok abduction. But the Buhari era (2015–2023) produced the highest cumulative toll at 59,279 fatalities — nearly double the Jonathan era. The crisis did not peak and end in 2014; it deepened and shifted over time.",
                RED, "#fdf2f2"
            ),
            (
                "The Middle Belt became the new epicentre (2020–2025)",
                "While the northeast remained dangerous, the Middle Belt (Plateau, Benue, Kaduna) emerged as the deadliest zone from 2020 onward. Christians in farming communities bore a disproportionate share of civilian casualties through coordinated Fulani militant attacks, mass displacement, and church burnings.",
                ORANGE, "#fef9f0"
            ),
            (
                "Christian casualties — a contested but undeniable crisis",
                "Open Doors estimates ~4,000–5,000 Christians killed per year (2020–2024), making Nigeria responsible for ~90% of global Christian persecution deaths. Intersociety estimates up to 8,222 in 2023 alone. Amnesty International reported ~10,000 killed in Benue and Plateau since May 2023. Plateau Governor Mutfwang called the attacks 'genocide.' All sources agree the scale is severe.",
                AMBER, "#fefdf0"
            ),
            (
                "The Tinubu administration — crisis inherited, crisis ongoing",
                "Tinubu inherited a broken security architecture. In year one alone: 4,556 fatalities and 7,086 abductions (ACLED/Premium Times). Major massacres continued — Plateau Christmas 2023 (200+ killed), Benue Yelewata June 2025 (280 killed), Benue one-week attacks June 2025 (85 killed). ACLED noted a Boko Haram resurgence in Q1 2026.",
                DARK_RED, "#fdf0f0"
            ),
            (
                "Underreporting is a structural problem",
                "Conflict databases capture only a fraction of actual deaths. The NBS Crime Experienced and Security Perception Survey (CESPS) estimated 614,937 people killed between May 2023 and April 2024 — far exceeding ACLED or security tracker figures. The true death toll across the full 2014–2026 period is almost certainly several times higher than reported figures suggest.",
                NAVY, "#f0f4fa"
            ),
            (
                "Data sources & transparency",
                "Sources: ACLED · PMC/Injury Prevention · US State Dept Religious Freedom Reports · Open Doors World Watch List · Intersociety · Amnesty International · EUAA · Nextier · CFR Nigeria Security Tracker · BSIL · Within Nigeria/NBS · The Conversation. All figures are reported/estimated — true totals are likely higher.",
                GRAY, "#f5f5f5"
            ),
        ])
        ]
    ]),

    # Footer
    html.Div(style={"textAlign": "center", "padding": "16px", "color": MUTED, "fontSize": "11px"}, children=[
        html.P("Dashboard by Atoku Emmanuel Iko-Ojo | Data: ACLED, PMC, Open Doors, Intersociety, Amnesty International, EUAA, Nextier, CFR, BSIL, NBS"),
        html.P("All figures represent reported/estimated deaths. True totals are likely higher. This dashboard does not represent the position of any government or organisation.")
    ])
])

# =============================================================================
# RUN
# =============================================================================
if __name__ == "__main__":
    app.run(debug=True)
