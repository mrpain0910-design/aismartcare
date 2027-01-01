import html
import streamlit as st
import doctors
from ui import icon

CSS = """<style>
.rhero{background:#101d36;border:1px solid #1e3a66;border-radius:16px;padding:18px;display:flex;justify-content:space-between;align-items:center;gap:16px;margin:10px 0}
.score{flex:none;width:110px;height:110px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.score b{width:90px;height:90px;border-radius:50%;background:#101d36;display:flex;align-items:center;justify-content:center;font-size:20px}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-bottom:14px}
.duo>div{border-radius:16px;padding:18px}.duo li{color:#b9c2d3}
.causes{background:#111f3a}.care{background:#0c3030}
.duo h4,.safe h4{margin:0 0 8px;font-size:18px}
.safe{background:#112b25;border-radius:16px;padding:18px;margin:14px 0}
.st-key-actions [data-testid="stHorizontalBlock"]{flex-wrap:nowrap}.st-key-actions [data-testid="stColumn"]{min-width:0}
.st-key-actions button{width:100%;min-height:62px;border-radius:14px;border:0;color:#fff;background:#17325c;font-weight:700}
.st-key-actions [data-testid="stDownloadButton"] button{background:#0857a8}
</style>"""

def items(values):
    values = [values] if isinstance(values, str) else values
    return "<ul>" + "".join(f"<li>{html.escape(str(v))}</li>" for v in values) + "</ul>"

def show(title, condition, conf, causes, care, explanation, specialist):
    st.markdown(CSS + f"<h2>{title}</h2>"
        f"<div class='rhero'><div><small style='color:#5ad7ff'>MODEL OUTPUT</small><h3>Possible condition: {html.escape(str(condition))}</h3><p>{html.escape(str(explanation))}</p></div>"
        f"<div class='score' style='background:conic-gradient(#22e58a {conf * 3.6}deg,#1d3a75 0)'><b>{conf:.1f}%</b></div></div>"
        f"<div class='duo'><div class='causes'><h4 style='color:#ffb45e'>{icon('bulb', '#ffffff')} Possible causes</h4>{items(causes)}</div>"
        f"<div class='care'><h4 style='color:#5ee6a0'>{icon('shield', '#ffffff')} Care guidance</h4>{items(care)}</div></div>", unsafe_allow_html=True)
    doctors.show(specialist)
    st.markdown(f"<div class='safe'><h4 style='color:#5ee6a0'>{icon('alert', '#ffffff')} Precautions & Medical Disclaimer</h4>"
        "AI results are educational, not a confirmed medical diagnosis. In an emergency, call 108.</div>", unsafe_allow_html=True)

def actions(pdf_bytes):
    with st.container(key="actions"):
        left, right = st.columns(2)
        left.download_button("Download Report", pdf_bytes, "smartcare_report.pdf", "application/pdf", on_click="ignore", use_container_width=True)
        right.button("New Analysis", use_container_width=True)  # the rerun clears the result
