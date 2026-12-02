Electricity Grid Demand & Market Analysis — Streamlit Dashboard
1. Files
- app.py — Streamlit dashboard application
- requirements.txt — Python packages
2. Prepare your data
Export your electricity fact table (ideally joined to the state and date dimensions) from MySQL as CSV or Excel.

Suggested fields:
- state_name
- a date/time field such as observation_time
- actual demand field such as actual_demand_mw
- optional peak demand field such as peak_demand_mw
- optional geography_type
The app tries to identify common column names automatically. If it cannot, choose the correct columns from the sidebar.
3. Run on your computer
Open Command Prompt / Terminal in this folder and run:
python -m venv .venv
Activate the environment:

Windows:
.venv\Scripts\activate
macOS / Linux:
source .venv/bin/activate
Install packages:
pip install -r requirements.txt
Start the dashboard:
streamlit run app.py
Streamlit will open the dashboard in your browser. Upload your CSV or Excel file using the sidebar.
4. Important interpretation note
The Total Demand card sums all selected rows. If your table contains repeated time observations for each state, this is a sum of state-time records, not a single national instantaneous demand figure. Use Average Demand for a per-record average, and confirm the fact-table grain before presenting totals.
5. No dummy data
The dashboard does not generate sample or dummy electricity records. It waits for your actual project dataset.