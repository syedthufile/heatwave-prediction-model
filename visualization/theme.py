import streamlit as st

CSS = """
<style>
:root { --background:#F7F7F2; --surface:#FFFFFF; --text:#202522; --secondary:#70766F; --sage:#758875; --terracotta:#D58C63; --border:#E8EAE4; }
.stApp { background: var(--background); color: var(--text); }
[data-testid="stSidebar"] { background:#FAFAF6; border-right:1px solid var(--border); }
[data-testid="stSidebar"] * { color:var(--text)!important; }
.block-container { padding-top:2rem; max-width:1380px; }
h1,h2,h3,h4,p,label,span,div { color:var(--text); }
h1 { font-size:30px!important; font-weight:650!important; letter-spacing:-0.02em; }
h2 { font-size:21px!important; }
.premium-card { background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:18px 20px; box-shadow:0 2px 10px rgba(32,37,34,.025); transition:180ms ease; }
.premium-card:hover { border-color:#D9DDD4; transform:translateY(-1px); box-shadow:0 8px 22px rgba(32,37,34,.055); }
.metric-label { color:var(--secondary); font-size:12px; text-transform:uppercase; letter-spacing:.05em; }
.metric-value { color:var(--text); font-size:27px; font-weight:650; margin-top:4px; }
.status-ok { color:#66836A; font-weight:600; }
.status-warn { color:#C66B4B; font-weight:600; }
.stButton button { background:#758875; color:white!important; border:none; border-radius:8px; transition:180ms ease; }
.stButton button:hover { background:#687C69; border:none; box-shadow:0 4px 12px rgba(117,136,117,.18); }
.stDataFrame { border:1px solid var(--border); border-radius:10px; overflow:hidden; }
@media(max-width:768px) { .block-container { padding:1rem .65rem!important; } h1 { font-size:24px!important; } .premium-card { padding:14px; } }
</style>
"""


def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)


def metric_card(label: str, value: object):
    st.markdown(
        f'<div class="premium-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div></div>',
        unsafe_allow_html=True,
    )
