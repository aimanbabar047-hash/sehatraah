import html
import json
import os
import sys
from pathlib import Path
from urllib.parse import quote_plus

import streamlit as st

# Copy Streamlit Cloud secrets into environment variables
try:
    for _k in ("GEMINI_API_KEY", "GEMINI_MODEL"):
        if _k in st.secrets:
            os.environ.setdefault(_k, str(st.secrets[_k]))
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))
from ai_service import classify  # noqa: E402

DATA_FILE = ROOT / "data" / "facilities.json"
CITY = "Faisalabad"

# label, icon, text colour, background colour
TYPES = {
    "lab": ("Laboratory", "🔬", "#0369A1", "#E0F2FE"),
    "hospital": ("Hospital", "🏥", "#B91C1C", "#FEE2E2"),
    "clinic": ("Clinic", "🩺", "#047857", "#D1FAE5"),
    "pharmacy": ("Pharmacy", "💊", "#B45309", "#FEF3C7"),
}

EXAMPLES = [
    "mujhe blood test karwana hai",
    "I need a pharmacy",
    "seene mein shadeed dard hai",
]

CSS = """
<style>
#MainMenu, footer, .stDeployButton {visibility: hidden; display: none;}
header[data-testid="stHeader"] {background: transparent;}
html, body, [class*="css"] {font-family: "Segoe UI", system-ui, -apple-system, Arial, sans-serif;}
.stApp {background: #F3F7F6; color: #1F2937;}
.block-container {max-width: 860px; padding-top: 1.2rem; padding-bottom: 3rem;}

.hero {background: linear-gradient(135deg, #0F766E 0%, #115E59 55%, #134E4A 100%);
  border-radius: 20px; padding: 34px 28px; text-align: center; color: #fff;
  box-shadow: 0 10px 30px rgba(15,118,110,0.25); margin-bottom: 22px;}
.hero .brand {font-size: 2.4rem; font-weight: 800; letter-spacing: 0.5px;}
.hero .tag {font-size: 1.05rem; opacity: 0.92; margin-top: 6px;}
.hero .langs {margin-top: 16px;}
.hero .langs span {display: inline-block; background: rgba(255,255,255,0.16);
  border: 1px solid rgba(255,255,255,0.3); padding: 4px 14px; border-radius: 999px;
  font-size: 0.85rem; margin: 0 4px;}

.stTextInput label p {color: #334155 !important; font-weight: 600;}
div[data-baseweb="input"] > div {background: #fff !important; border: 1.5px solid #CBD5E1;
  border-radius: 12px; min-height: 50px;}
div[data-baseweb="input"] input {color: #111827 !important; font-size: 1rem;}
[data-testid="stForm"] {border: none !important; padding: 0 !important; background: transparent;}

.stButton > button, .stFormSubmitButton > button {border-radius: 12px; font-weight: 600;
  border: 1.5px solid #B5DCD5; background: #fff; color: #0F766E; transition: all 0.15s;}
.stButton > button:hover, .stFormSubmitButton > button:hover {border-color: #0F766E; background: #E6F4F1;}
[data-testid="stBaseButton-primaryFormSubmit"], [data-testid="stBaseButton-primary"],
button[kind="primaryFormSubmit"], button[kind="primary"] {background: #0F766E !important;
  border: none !important; color: #fff !important; min-height: 50px;}
[data-testid="stBaseButton-primaryFormSubmit"] p, [data-testid="stBaseButton-primary"] p,
button[kind="primaryFormSubmit"] p, button[kind="primary"] p {color: #fff !important;}
[data-testid="stBaseButton-primaryFormSubmit"]:hover, button[kind="primaryFormSubmit"]:hover
  {background: #115E59 !important;}
.stButton > button p {font-size: 0.85rem;}

.hint {color: #64748B; font-size: 0.85rem; margin: 6px 0 6px;}

.stats {display: flex; gap: 12px; margin: 22px 0 8px; flex-wrap: wrap;}
.stat {flex: 1; min-width: 120px; background: #fff; border: 1px solid #E2E8F0; border-radius: 14px;
  padding: 14px; text-align: center; box-shadow: 0 2px 8px rgba(15,23,42,0.04);}
.stat .n {font-size: 1.6rem; font-weight: 800; color: #0F766E;}
.stat .l {font-size: 0.8rem; color: #64748B;}

.steps {display: flex; gap: 12px; margin-top: 12px; flex-wrap: wrap;}
.step {flex: 1; min-width: 200px; background: #fff; border: 1px solid #E2E8F0; border-radius: 14px;
  padding: 16px; box-shadow: 0 2px 8px rgba(15,23,42,0.04);}
.step .num {display: inline-block; width: 28px; height: 28px; line-height: 28px; text-align: center;
  border-radius: 50%; background: #0F766E; color: #fff; font-weight: 700; margin-bottom: 8px;}
.step b {display: block; color: #1F2937; margin-bottom: 4px;}
.step span {color: #64748B; font-size: 0.88rem;}

.urgent {background: #FEF2F2; border: 2px solid #DC2626; border-radius: 14px; padding: 16px 18px;
  color: #991B1B; margin: 18px 0 14px;}
.urgent .t {font-size: 1.05rem; font-weight: 800; margin-bottom: 4px;}
.urgent .n {margin-top: 8px; font-weight: 700;}

.summary {background: #fff; border: 1px solid #CDE7E2; border-left: 6px solid #0F766E;
  border-radius: 14px; padding: 16px 18px; margin: 18px 0 14px;
  box-shadow: 0 2px 10px rgba(15,118,110,0.08);}
.summary .k {font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.08em; color: #64748B;}
.summary .p {margin-top: 6px; color: #334155;}

.pill {display: inline-block; padding: 4px 12px; border-radius: 999px; font-size: 0.82rem; font-weight: 700;}
.count {color: #475569; font-weight: 600; margin: 8px 2px 10px;}

.card {background: #fff; border: 1px solid #E2E8F0; border-radius: 16px; padding: 18px 20px;
  margin-bottom: 14px; box-shadow: 0 4px 14px rgba(15,23,42,0.06);}
.card .top {display: flex; justify-content: space-between; align-items: flex-start; gap: 10px;}
.card .name {font-size: 1.1rem; font-weight: 700; color: #0F172A; line-height: 1.3;}
.card .row {display: flex; gap: 10px; margin-top: 9px; color: #334155; font-size: 0.93rem;}
.card .ico {width: 20px; text-align: center;}
.card .na {color: #94A3B8; font-style: italic;}
.chips {margin-top: 12px;}
.chip {display: inline-block; background: #F1F5F9; color: #334155; border-radius: 8px;
  padding: 3px 10px; font-size: 0.8rem; margin: 0 6px 6px 0;}
.foot {display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
  margin-top: 12px; padding-top: 12px; border-top: 1px solid #F1F5F9;}
.badge {padding: 3px 10px; border-radius: 8px; font-size: 0.76rem; font-weight: 700;}
.badge.ok {background: #DCFCE7; color: #166534;}
.badge.warn {background: #FEF3C7; color: #92400E;}
.src {color: #94A3B8; font-size: 0.75rem; margin-top: 8px;}
.actions a {display: inline-block; text-decoration: none; font-size: 0.85rem; font-weight: 600;
  padding: 6px 14px; border-radius: 10px; margin-left: 6px; border: 1.5px solid #0F766E; color: #0F766E;}
.actions a.fill {background: #0F766E; color: #fff;}

.empty {background: #fff; border: 1px dashed #CBD5E1; border-radius: 14px; padding: 18px;
  color: #475569; text-align: center;}
.disclaimer {margin-top: 30px; padding: 14px 16px; background: #fff; border: 1px solid #E2E8F0;
  border-radius: 12px; color: #64748B; font-size: 0.8rem; text-align: center;}
</style>
"""


def e(value):
    return html.escape(str(value)) if value is not None else ""


def load_facilities():
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def find_facilities(category, limit=5):
    if category not in TYPES:
        return []
    items = [x for x in load_facilities() if x.get("type") == category]
    return items[:limit]


def pill(category):
    label, icon, fg, bg = TYPES.get(category, ("Not sure", "❔", "#475569", "#F1F5F9"))
    return f'<span class="pill" style="color:{fg};background:{bg};">{icon} {label}</span>'


def row(icon, value):
    inner = e(value) if value else '<span class="na">Not available</span>'
    return f'<div class="row"><span class="ico">{icon}</span><span>{inner}</span></div>'


def facility_card(f):
    services = f.get("services") or []
    chips = "".join(f'<span class="chip">{e(s)}</span>' for s in services)
    services_html = (
        f'<div class="chips">{chips}</div>'
        if chips
        else '<div class="chips"><span class="na" style="color:#94A3B8;font-style:italic;">Services not available</span></div>'
    )

    if f.get("verified"):
        badge = '<span class="badge ok">✔ Verified</span>'
    else:
        badge = '<span class="badge warn">Unverified: please confirm before visiting</span>'

    actions = ""
    phone = f.get("phone")
    if phone:
        tel = "".join(ch for ch in str(phone) if ch.isdigit() or ch == "+")
        actions += f'<a class="fill" href="tel:{e(tel)}">📞 Call</a>'
    query = quote_plus(f"{f.get('name', '')} {f.get('address') or CITY}")
    maps = f"https://www.google.com/maps/search/?api=1&query={query}"
    actions += f'<a href="{e(maps)}" target="_blank">📍 Maps</a>'

    return (
        '<div class="card">'
        f'<div class="top"><div class="name">{e(f.get("name"))}</div>{pill(f.get("type"))}</div>'
        + row("📍", f.get("address"))
        + row("📞", phone)
        + row("🕒", f.get("hours"))
        + services_html
        + f'<div class="foot">{badge}<div class="actions">{actions}</div></div>'
        + f'<div class="src">Source: {e(f.get("source"))}</div>'
        "</div>"
    )


def welcome(facilities):
    counts = {}
    for x in facilities:
        counts[x.get("type")] = counts.get(x.get("type"), 0) + 1
    st.markdown(
        '<div class="stats">'
        f'<div class="stat"><div class="n">{len(facilities)}</div><div class="l">Facilities listed</div></div>'
        f'<div class="stat"><div class="n">{counts.get("lab", 0)}</div><div class="l">Laboratories</div></div>'
        f'<div class="stat"><div class="n">{counts.get("hospital", 0) + counts.get("clinic", 0)}</div><div class="l">Hospitals and clinics</div></div>'
        f'<div class="stat"><div class="n">{counts.get("pharmacy", 0)}</div><div class="l">Pharmacies</div></div>'
        "</div>"
        '<div class="steps">'
        '<div class="step"><div class="num">1</div><b>Describe your need</b><span>Write in Urdu, Roman Urdu or English.</span></div>'
        '<div class="step"><div class="num">2</div><b>AI finds the facility type</b><span>Lab, clinic, hospital or pharmacy. No diagnosis.</span></div>'
        f'<div class="step"><div class="num">3</div><b>See matching places</b><span>Real {CITY} listings with call and map links.</span></div>'
        "</div>",
        unsafe_allow_html=True,
    )


def pick(example):
    st.session_state.query = example
    st.session_state.run = True


st.set_page_config(
    page_title="SehatRaah | Healthcare Navigator",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.markdown(CSS, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🩺 SehatRaah")
    st.write("A healthcare navigation assistant. It helps you decide which type of facility to visit.")
    st.markdown("**What it does not do**")
    st.write("It does not diagnose, prescribe medicines or give treatment advice.")
    st.markdown("**About the data**")
    st.write(
        f"Sample listings for {CITY} collected from Google Maps. "
        "Every entry is marked unverified until it is checked."
    )

st.markdown(
    '<div class="hero">'
    '<div class="brand">🩺 SehatRaah</div>'
    '<div class="tag">Find the right healthcare facility, in your language</div>'
    '<div class="langs"><span>English</span><span>Roman Urdu</span><span>اردو</span></div>'
    "</div>",
    unsafe_allow_html=True,
)

if "query" not in st.session_state:
    st.session_state.query = ""

with st.form("search_form", clear_on_submit=False):
    c1, c2 = st.columns([5, 1.4])
    with c1:
        st.text_input(
            "What healthcare help do you need?",
            key="query",
            placeholder="e.g. mujhe blood test karwana hai",
        )
    with c2:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Search", type="primary", use_container_width=True)

st.markdown('<div class="hint">Try an example:</div>', unsafe_allow_html=True)
cols = st.columns(len(EXAMPLES))
for col, ex in zip(cols, EXAMPLES):
    col.button(ex, on_click=pick, args=(ex,), use_container_width=True)

if submitted:
    st.session_state.run = True

if st.session_state.get("run"):
    st.session_state.run = False
    q = st.session_state.query.strip()
    if not q:
        st.session_state.result = "empty"
    else:
        with st.spinner("Finding the right facilities..."):
            ai = classify(q)
            items = find_facilities(ai.get("category"))
        st.session_state.result = (ai, items)

result = st.session_state.get("result")

if result == "empty":
    st.warning("Please write your healthcare need first.")
elif result:
    ai, items = result

    if ai.get("urgent"):
        msg = ai.get("urgent_message") or "Please seek immediate professional care."
        st.markdown(
            '<div class="urgent"><div class="t">⚠️ This may be urgent</div>'
            f"<div>{e(msg)}</div>"
            '<div class="n">Go to the nearest hospital now or call Rescue 1122.</div></div>',
            unsafe_allow_html=True,
        )

    category = ai.get("category")
    explanation = ai.get("explanation") or "Here is what we found for you."
    st.markdown(
        '<div class="summary"><div class="k">Suggested facility type</div>'
        f'<div style="margin-top:8px;">{pill(category)}</div>'
        f'<div class="p">{e(explanation)}</div></div>',
        unsafe_allow_html=True,
    )

    if items:
        st.markdown(
            f'<div class="count">{len(items)} matching facilit{"y" if len(items) == 1 else "ies"} in {CITY}</div>',
            unsafe_allow_html=True,
        )
        for f in items:
            st.markdown(facility_card(f), unsafe_allow_html=True)
    else:
        st.markdown(
            '<div class="empty">No facilities found for this request yet.<br>'
            "Try describing your need in a different way.</div>",
            unsafe_allow_html=True,
        )
else:
    welcome(load_facilities())

st.markdown(
    '<div class="disclaimer">SehatRaah is a navigation helper only. It does not diagnose, '
    "prescribe or replace a healthcare professional. In an emergency, go to the nearest "
    "hospital immediately.</div>",
    unsafe_allow_html=True,
)
