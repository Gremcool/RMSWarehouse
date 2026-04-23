import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime, timedelta

# 1. Page Config
st.set_page_config(page_title="RSM Operations Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS to hide Streamlit elements and maximize workspace
st.markdown("""
    <style>
        [data-testid="stSidebar"] {display: none;}
        [data-testid="stHeader"] {display: none;}
        .block-container {padding: 0rem; margin: 0.5rem; max-width: 100%;}
        iframe {width: 100%; border: none;}
    </style>
""", unsafe_allow_html=True)

# 2. Dynamic Month Calculation (Last 5 Months)
def get_months(n=5):
    m = []
    for i in range(n):
        date = datetime.now().replace(day=1) - timedelta(days=i*30)
        m.append(date.strftime("%b").upper())
    return m[::-1]

m = get_months()

# 3. Data Dictionary
data = {
    "stock_acc": "98", "plan_ach": "95", "corr": "66", "pi_inv": "54", 
    "pi_handed": "12", "pi_corr_fin": "10", "pick_var": "10",
    "dts_base": "5", "dts_actual": "3"
}

# 4. HTML Template 
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; font-size: 8.5pt; color: #1e293b; margin: 0; padding: 10px; background: #f1f5f9; }}
        .header-banner {{ background: #fff; padding: 12px 20px; margin-bottom: 12px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); border-left: 8px solid #1a365d; }}
        
        .dashboard-grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 12px; }}
        .column {{ display: flex; flex-direction: column; gap: 12px; }}
        
        .card {{ background: white; border-radius: 16px; padding: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.05); display: flex; flex-direction: column; position: relative; border: 1px solid rgba(0,0,0,0.05); }}
        .card::before {{ content: ""; position: absolute; top: 0; left: 0; right: 0; height: 6px; border-radius: 16px 16px 0 0; }}
        
        .ib-c::before {{ background: #0d9488; }} .iv-c::before {{ background: #d97706; }} 
        .ob-c::before {{ background: #db2777; }} .pk-c::before {{ background: #7c3aed; }} .op-c::before {{ background: #2563eb; }}
        
        .card-title {{ font-size: 11pt; font-weight: 800; margin-bottom: 10px; text-transform: uppercase; letter-spacing: 0.5px; }}
        .ib-c .card-title {{ color: #0d9488; }} .iv-c .card-title {{ color: #d97706; }} .ob-c .card-title {{ color: #db2777; }}
        .pk-c .card-title {{ color: #7c3aed; }} .op-c .card-title {{ color: #2563eb; }}
        
        table {{ width: 100%; border-collapse: collapse; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; margin-bottom: 10px; }}
        th {{ background: #334155; color: white; padding: 5px; font-size: 7.2pt; text-transform: uppercase; border-right: 1px solid rgba(255,255,255,0.2); }}
        .ib-c th {{ background: #0d9488; }} .iv-c th {{ background: #d97706; }} .ob-c th {{ background: #db2777; }} 
        .pk-c th {{ background: #7c3aed; }} .op-c th {{ background: #2563eb; }}
        
        td {{ border: 1px solid #f1f5f9; padding: 4.5px; text-align: center; }}
        tr:nth-child(even) {{ background-color: #f8fafc; }}
        .sum-r {{ font-weight: 700; background: #f1f5f9 !important; border-top: 1.5pt solid #cbd5e1; }}

        .bar-wrap {{ background: #f8fafc; border-radius: 12px; padding: 10px; border: 1px dashed #cbd5e1; display: flex; align-items: flex-end; justify-content: space-around; height: 50pt; width: 60px; margin-left: auto; }}
        .bar {{ width: 22px; border-radius: 4px 4px 0 0; color: white; font-weight: bold; display: flex; align-items: center; justify-content: center; font-size: 8pt; }}
        .b-base {{ background: #64748b; height: 40pt; }} .b-act {{ background: #0ea5e9; height: 24pt; }}
        
        /* Enlarged Gauge Styling */
        .gauge-section {{ display: flex; flex-direction: column; align-items: center; justify-content: center; margin-top: auto; padding: 30px 0; }}
        .gauge-title {{ font-weight: 800; text-transform: uppercase; color: #d97706; font-size: 13pt; margin-bottom: 15px; }}
        .gauge-wrap {{ width: 120pt; height: 120pt; border-radius: 50%; background: conic-gradient(#d97706 0% {data['stock_acc']}%, #ef4444 {data['stock_acc']}% 100%); display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 20px rgba(0,0,0,0.1); }}
        .gauge-inner {{ width: 95pt; height: 95pt; background: white; border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
        
        .performance-footer {{ margin-top: auto; padding-top: 10px; }}
        .perf-header {{ background: #334155; color: white; padding: 4px 10px; font-weight: bold; font-size: 7.5pt; border-radius: 4px 4px 0 0; text-transform: uppercase; }}
    </style>
</head>
<body>
    <div class="header-banner"><h1 class="header-title" style="margin:0;">RSM Operations Dashboard</h1></div>
    <div class="dashboard-grid">
        
        <div class="column">
            <div class="card ib-c">
                <div class="card-title">📦 Inbound</div>
                <table>
                    <tr><th>Period</th><th>Planned</th><th>Processed</th><th>Unplanned</th></tr>
                    <tr><td>Wk 1</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 2</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 3</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 4</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 5</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[2]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[3]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[4]}</td><td></td><td></td><td></td></tr>
                </table>
                <div style="display: flex; align-items: center;">
                    <div style="flex:1; background:#f0fdfa; border:1px solid #ccfbf1; padding:10px; border-radius:10px;">
                        <div style="display:flex; justify-content:space-between"><span>Base</span><b>{data['dts_base']}d</b></div>
                        <div style="display:flex; justify-content:space-between; color:#0d9488"><span>Actual</span><b>{data['dts_actual']}d</b></div>
                    </div>
                    <div class="bar-wrap"><div class="bar b-base">5</div><div class="bar b-act">3</div></div>
                </div>
            </div>
            
            <div class="card pk-c">
                <div class="card-title">🎯 Picking</div>
                <table>
                    <tr><th>Period</th><th>Processed</th><th>Picked</th><th>Variances</th></tr>
                    <tr><td>Wk 1</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 2</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 3</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 4</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 5</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[2]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[3]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[4]}</td><td></td><td></td><td></td></tr>
                </table>
                <div class="performance-footer">
                    <div class="perf-header" style="background:#7c3aed;">Picking Accuracy</div>
                    <table>
                        <tr><th>{m[0]}</th><th>{m[1]}</th><th>{m[2]}</th><th>{m[3]}</th><th>{m[4]}</th></tr>
                        <tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
                    </table>
                </div>
            </div>
        </div>

        <div class="column">
            <div class="card iv-c" style="flex: 1;">
                <div class="card-title">📊 Inventory Management</div>
                <table>
                    <tr><th>Cycle Counting</th><th>Acc.</th><th>Plan</th><th>Act.</th><th>Var</th></tr>
                    <tr><td>Wk 1</td><td>87%</td><td>344</td><td>300</td><td>6</td></tr>
                    <tr><td>Wk 2</td><td>116%</td><td>344</td><td>400</td><td>5</td></tr>
                    <tr><td>Wk 3</td><td>81%</td><td>344</td><td>280</td><td>4</td></tr>
                    <tr><td>Wk 4</td><td>87%</td><td>344</td><td>300</td><td>6</td></tr>
                    <tr><td>Wk 5</td><td>116%</td><td>344</td><td>400</td><td>7</td></tr>
                    <tr><td>Wk 6</td><td>81%</td><td>344</td><td>280</td><td>5</td></tr>
                    <tr><td>Wk 7</td><td>87%</td><td>344</td><td>300</td><td>6</td></tr>
                    <tr><td>Wk 8</td><td>116%</td><td>344</td><td>400</td><td>7</td></tr>
                    <tr><td>Wk 9</td><td>81%</td><td>344</td><td>280</td><td>5</td></tr>
                    <tr><td>Wk 10</td><td>87%</td><td>344</td><td>300</td><td>8</td></tr>
                    <tr><td>Wk 11</td><td>116%</td><td>344</td><td>400</td><td>4</td></tr>
                    <tr><td>Wk 12</td><td>81%</td><td>344</td><td>280</td><td>5</td></tr>
                    <tr class="sum-r"><td>Total</td><td>{data['plan_ach']}%</td><td>4128</td><td>3920</td><td>{data['corr']}</td></tr>
                </table>
                
                <div style="display:flex; flex-direction:column; gap:12px; margin: 25px 0; font-size:10.5pt; border-top: 1px solid #eee; padding-top:15px;">
                    <div style="display:flex; justify-content:space-between"><span>Planning Achieved</span><b style="color:#d97706">{data['plan_ach']}%</b></div>
                    <div style="display:flex; justify-content:space-between"><span>Total Corrections (mth)</span><b>{data['corr']}</b></div>
                    <div style="display:flex; justify-content:space-between"><span>PI Corrected by INV</span><b>{data['pi_inv']}</b></div>
                    <div style="display:flex; justify-content:space-between"><span>PI Handed to FIN</span><b>{data['pi_handed']}</b></div>
                    <div style="display:flex; justify-content:space-between; border-bottom: 1px solid #eee; padding-bottom:10px;"><span>PI Corrected by FIN</span><b>{data['pi_corr_fin']}</b></div>
                    <div style="display:flex; justify-content:space-between"><span>Picking Variances</span><b>{data['pick_var']}</b></div>
                </div>

                <div class="gauge-section">
                    <div class="gauge-title">Stock Accuracy</div>
                    <div class="gauge-wrap">
                        <div class="gauge-inner">
                            <b style="font-size:26pt; color:#d97706;">{data['stock_acc']}%</b>
                            <span style="font-size:9pt; color:#ef4444; font-weight: bold;">2% ERR</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="column">
            <div class="card ob-c">
                <div class="card-title">🚚 Outbound</div>
                <table>
                    <tr><th>Period</th><th>Planned</th><th>Processed</th><th>Spec.</th></tr>
                    <tr><td>Wk 1</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 2</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 3</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 4</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 5</td><td></td><td></td><td></td></tr>
                    <tr style="background:#fff1f2; font-weight:700; color:#db2777; font-size:6.5pt;"><td colspan="4">TRUCK UTILIZATION</td></tr>
                    <tr><td>70% Utl.</td><td></td><td></td><td></td></tr>
                    <tr><td>90% Utl.</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[2]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[3]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[4]}</td><td></td><td></td><td></td></tr>
                </table>
                <div class="performance-footer">
                    <div class="perf-header" style="background:#db2777;">OTIF Performance</div>
                    <table>
                        <tr><th>{m[2]}</th><th>{m[3]}</th><th>{m[4]}</th></tr>
                        <tr><td>-</td><td>-</td><td>-</td></tr>
                    </table>
                </div>
            </div>

            <div class="card op-c">
                <div class="card-title">🔄 Order Process</div>
                <table>
                    <tr><th>Period</th><th>Rec.</th><th>Lines Rec.</th><th>Lines Proc.</th></tr>
                    <tr><td>Wk 1</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 2</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 3</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 4</td><td></td><td></td><td></td></tr>
                    <tr><td>Wk 5</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[2]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[3]}</td><td></td><td></td><td></td></tr>
                    <tr class="sum-r"><td>{m[4]}</td><td></td><td></td><td></td></tr>
                </table>
                <div class="performance-footer">
                    <div class="perf-header" style="background:#2563eb;">Infill & Processing</div>
                    <table>
                        <tr><th>Metric</th><th>{m[0]}</th><th>{m[1]}</th><th>{m[2]}</th><th>{m[3]}</th><th>{m[4]}</th></tr>
                        <tr><td>Infill Rate</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
                        <tr><td>Processing</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
                    </table>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

components.html(html_content, height=1200)