import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
from datetime import datetime
import base64
import textwrap


# ==========================================================
# 1. LOCAL BACKGROUND IMAGE & CSS LOADER
# ==========================================================

def apply_local_background(image_path_str):
    img_path = Path(image_path_str)
    if img_path.exists():
        with open(img_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode()

        bg_css = textwrap.dedent(f"""
            <style>
            .stApp {{
                background-color: #f1f5f9;
                background-image:
                    linear-gradient(180deg, rgba(241, 245, 249, 0.55) 0%, rgba(226, 232, 240, 0.65) 100%),
                    url("data:image/png;base64,{encoded}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            </style>
        """).strip()
        st.markdown(bg_css, unsafe_allow_html=True)


def load_css(css_file="styles.css"):
    css_path = Path(__file__).resolve().parent / css_file
    if not css_path.exists():
        st.error(f"CSS file not found: {css_path}")
        return

    with open(css_path, "r", encoding="utf-8") as file:
        css = file.read()

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ==========================================================
# 2. CORPORATE HEADER (LEFT LOGO, CENTER TITLE, RIGHT CLOCK) & ANIMATED KPIs
# ==========================================================

def render_header_and_kpis(kpis, top_state_name="N/A", top_state_mw=0.0):
    now = datetime.now()
    initial_date = now.strftime("%A, %d %b %Y")
    initial_time = now.strftime("%I:%M:%S %p")

    def safe_num(val, default=0.0):
        try:
            if val is None or val != val:
                return default
            return float(val)
        except (ValueError, TypeError):
            return default

    avg_demand = safe_num(kpis.get("average_demand"))
    max_demand = safe_num(kpis.get("maximum_demand"))
    peak_util = safe_num(kpis.get("peak_utilization"))
    avg_freq = safe_num(kpis.get("average_frequency"), 50.000)
    state_count = int(safe_num(kpis.get("state_count"), 0))

    html_block = textwrap.dedent(f"""
    <!DOCTYPE html>
    <html>
    <head>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Inter', sans-serif;
        }}
        body {{
            background: transparent;
            overflow: hidden;
            padding: 2px 2px 8px 2px;
        }}

        @keyframes slideDown {{
            from {{ opacity: 0; transform: translateY(-10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes pulseDot {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50% {{ opacity: 0.45; transform: scale(1.25); }}
        }}

        /* --- TOP HEADER BAR --- */
        .top-header {{
            background: rgba(255, 255, 255, 0.96);
            border: 1px solid #cbd5e1;
            border-top: 4px solid #0f2942;
            border-radius: 12px;
            padding: 14px 22px;
            margin-bottom: 14px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
            display: grid;
            grid-template-columns: 1fr 2.2fr 1fr;
            align-items: center;
            animation: slideDown 0.45s ease-out;
        }}

        .logo-area {{
            display: flex;
            align-items: center;
            gap: 11px;
        }}

        .logo-mark {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, #0f2942 0%, #1d4ed8 100%);
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 19px;
            font-weight: 800;
            box-shadow: 0 3px 8px rgba(29, 78, 216, 0.25);
        }}

        .logo-name {{
            font-size: 16px;
            font-weight: 800;
            color: #0f2942;
            letter-spacing: 0.6px;
            line-height: 1.1;
        }}

        .logo-sub {{
            font-size: 10.5px;
            font-weight: 600;
            color: #64748b;
            margin-top: 2px;
            display: flex;
            align-items: center;
            gap: 5px;
        }}

        .live-dot {{
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #10b981;
            display: inline-block;
            animation: pulseDot 1.8s infinite;
        }}

        .title-area {{
            text-align: center;
        }}

        .main-title {{
            font-size: 21px;
            font-weight: 800;
            color: #0f2942;
            letter-spacing: -0.3px;
        }}

        .sub-title {{
            font-size: 12px;
            color: #475569;
            margin-top: 3px;
            font-weight: 500;
        }}

        .datetime-area {{
            justify-self: end;
            text-align: right;
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 9px;
            padding: 7px 14px;
        }}

        .date-line {{
            font-size: 11.5px;
            font-weight: 700;
            color: #0f172a;
        }}

        .time-line {{
            font-size: 12px;
            font-weight: 700;
            color: #1d4ed8;
            margin-top: 2px;
            font-variant-numeric: tabular-nums;
        }}

        /* --- 5 CORPORATE KPI CARDS --- */
        .kpi-row {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
        }}

        .kpi-box {{
            background: rgba(255, 255, 255, 0.96);
            border: 1px solid #cbd5e1;
            border-radius: 11px;
            padding: 14px 16px;
            box-shadow: 0 3px 10px rgba(15, 23, 42, 0.05);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            animation: slideDown 0.55s ease-out;
        }}

        .kpi-box:hover {{
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.1);
        }}

        .kpi-box:nth-child(1) {{ border-top: 3.5px solid #1d4ed8; }}
        .kpi-box:nth-child(2) {{ border-top: 3.5px solid #0d9488; }}
        .kpi-box:nth-child(3) {{ border-top: 3.5px solid #d97706; }}
        .kpi-box:nth-child(4) {{ border-top: 3.5px solid #4f46e5; }}
        .kpi-box:nth-child(5) {{ border-top: 3.5px solid #059669; }}

        .kpi-label {{
            font-size: 10.5px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            color: #64748b;
            margin-bottom: 6px;
        }}

        .kpi-number {{
            font-size: 22px;
            font-weight: 800;
            color: #0f172a;
            line-height: 1.15;
            font-variant-numeric: tabular-nums;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}

        .kpi-caption {{
            font-size: 11px;
            color: #64748b;
            margin-top: 6px;
            font-weight: 500;
        }}
    </style>
    </head>
    <body>
        <div class="top-header">
            <div class="logo-area">
                <div class="logo-mark">⚡</div>
                <div>
                    <div class="logo-name">GRIDPULSE</div>
                    <div class="logo-sub"><span class="live-dot"></span> India Grid Telemetry</div>
                </div>
            </div>

            <div class="title-area">
                <div class="main-title">Electricity Grid Demand &amp; Market Analysis</div>
                <div class="sub-title">India – State-wise Demand Monitoring, Peak Load &amp; Frequency Stability</div>
            </div>

            <div class="datetime-area">
                <div class="date-line" id="live-date">{initial_date}</div>
                <div class="time-line" id="live-clock">{initial_time}</div>
            </div>
        </div>

        <div class="kpi-row">
            <div class="kpi-box">
                <div class="kpi-label">Highest Single-State Demand</div>
                <div class="kpi-number count-up" data-target="{max_demand}" data-decimals="0" data-suffix=" MW">0 MW</div>
                <div class="kpi-caption">Peak leader: {top_state_name}</div>
            </div>

            <div class="kpi-box">
                <div class="kpi-label">Average State Demand</div>
                <div class="kpi-number count-up" data-target="{avg_demand}" data-decimals="0" data-suffix=" MW">0 MW</div>
                <div class="kpi-caption">Across {state_count} active states/UTs</div>
            </div>

            <div class="kpi-box">
                <div class="kpi-label">Top Load Center (Avg)</div>
                <div class="kpi-number">{top_state_name}</div>
                <div class="kpi-caption">Mean load: {top_state_mw:,.0f} MW</div>
            </div>

            <div class="kpi-box">
                <div class="kpi-label">Peak Capacity Utilization</div>
                <div class="kpi-number count-up" data-target="{peak_util}" data-decimals="1" data-suffix="%">0.0%</div>
                <div class="kpi-caption">Actual demand vs. peak capacity</div>
            </div>

            <div class="kpi-box">
                <div class="kpi-label">Average Grid Frequency</div>
                <div class="kpi-number count-up" data-target="{avg_freq}" data-decimals="3" data-suffix=" Hz">50.000 Hz</div>
                <div class="kpi-caption">IEGC band: 49.90 – 50.05 Hz</div>
            </div>
        </div>

        <script>
            function updateClock() {{
                const now = new Date();
                const dOpts = {{ weekday: 'long', day: '2-digit', month: 'short', year: 'numeric' }};
                const tOpts = {{ hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: true }};
                document.getElementById('live-date').textContent = now.toLocaleDateString('en-GB', dOpts);
                document.getElementById('live-clock').textContent = now.toLocaleTimeString('en-US', tOpts);
            }}
            setInterval(updateClock, 1000);

            document.querySelectorAll('.count-up').forEach(el => {{
                const target = parseFloat(el.getAttribute('data-target')) || 0;
                const decimals = parseInt(el.getAttribute('data-decimals')) || 0;
                const suffix = el.getAttribute('data-suffix') || '';
                const startVal = decimals === 3 ? 49.5 : 0;
                const duration = 850;
                const startTime = performance.now();

                function step(nowTime) {{
                    const p = Math.min((nowTime - startTime) / duration, 1);
                    const ease = 1 - Math.pow(1 - p, 3);
                    const val = startVal + (target - startVal) * ease;
                    el.textContent = val.toLocaleString('en-US', {{
                        minimumFractionDigits: decimals,
                        maximumFractionDigits: decimals
                    }}) + suffix;
                    if (p < 1) requestAnimationFrame(step);
                }}
                requestAnimationFrame(step);
            }});
        </script>
    </body>
    </html>
    """).strip()

    components.html(html_block, height=195, scrolling=False)


# ==========================================================
# 3. SECTION BAR & FOOTER
# ==========================================================

def render_section_bar(title, note=""):
    html = textwrap.dedent(f"""
        <div class="section-header-bar">
            <div class="section-header-title">{title}</div>
            <div class="section-header-note">{note}</div>
        </div>
    """).strip()
    st.markdown(html, unsafe_allow_html=True)


def render_footer():
    html = textwrap.dedent("""
        <div class="corp-footer">
            <strong>Electricity Grid Demand &amp; Market Analysis</strong> &nbsp;|&nbsp;
            Data Source: India Energy Atlas API &nbsp;|&nbsp; MongoDB Atlas → MySQL Analytical Warehouse
        </div>
    """).strip()
    st.markdown(html, unsafe_allow_html=True)