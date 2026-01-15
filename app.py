import streamlit as st 
import pandas as pd 

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRm8dwLImgutCHbSSWXm5JYCWVSUzgcyRtW_4taOvRtpUdgaXG45rkcuswTlDCnL0kuJMWR3bdc5iYq/pub?gid=0&single=true&output=csv" 
             

st.set_page_config(page_title="Project Trust Dashboaerd", page_icon="🛡️", layout="centered")

st.markdown("""
            <style>
            # .main {background-color: #f5f7f9; }
            .stMetrics { background-color: #ffffff; padding: 15px; border-radius: 1px; box-shadow: 0px 2px 4px rgba(0,0,0,0.050; }
            </style>
            """, unsafe_allow_html=True)

# Prompt for password input
password = st.text_input("Enter password:", type="password")

if password == "Trust2026":
    st.title("🛡️ Project Fund Transparency")
    st.write("Welcome, Shareholder, Here is the real-time status of our collective funds.")
    st.divider()

    # Fetching data from Google sheets
    @st.cache_data(ttl=60)
    def load_data():
        df = pd.read_csv(SHEET_URL)
        return df

    try:
        df = load_data()
        #calculations 
        total_collected = df['Amount'].sum()
        goal = 20000
        progress_per = min(total_collected / goal, 1.0)

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Collected", f"Ksh{total_collected:,.2f}")
        col2.metric("Goal", f"Ksh{goal:,.2f}")
        col3.metric("Contributors", len(df))
        
        #Visual progress
        st.write(f"### 📈 Progress to Goal : {progress_per*100:.1f}%")
        st.progress(progress_per)

        #Transaction Table 
        st.write("### 📋 Recent Transactions")
        formatted_df = df.copy()
        if 'Amount' in formatted_df.columns:
            formatted_df['Amount'] = formatted_df['Amount'].map('Ksh {:,.2f}'.format)
        st.dataframe(formatted_df, use_container_width=True)

    except Exception as e: 
        st.warning("⚠️ Connected to local server, but live Google Sheet not found.")
        st.info("Error details: {}".format(e))
        st.info("Displaying Demo Data for Layout Preview:")
        demo_data = {
            "Date": ["2026-01-01", "2026-01-05", "2026-01-10"],
            "Description": ["Opening Balance", "Member 001", "Member 002"],
            "Amount": [500, 1500, 200]
        }
        st.table(pd.DataFrame(demo_data))

else:
    st.header("🛡️ Project Trust Portal")
    st.info("Please enter the authorized password in the sidebar to view the ledger.")
    st.image("https://img.icon8.com/illustrations/external-fauzidea-flat-fauzidea/128/external-lock-ecommerce-fauzidea-flat-fauzidea.png")
