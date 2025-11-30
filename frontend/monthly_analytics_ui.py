import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL = "http://localhost:8000"


def monthly_analytics_tab():
    st.write("### 📅 Monthly Expense Analytics")
    st.info("View expense breakdown for all months of the current year")

    if st.button("Get Monthly Analytics", type="primary"):
        try:
            response = requests.post(f"{API_URL}/analytics/monthwise")

            if response.status_code == 200:
                analytics_data = response.json()

                if analytics_data:
                    # Convert to DataFrame
                    data = {
                        "Month": list(analytics_data.keys()),
                        "Total": [analytics_data[month]["total"] for month in analytics_data],
                        "Percentage": [analytics_data[month]["percentage"] for month in analytics_data]
                    }

                    df = pd.DataFrame(data)

                    # Calculate total expenses
                    total_expenses = df["Total"].sum()
                    current_year = datetime.now().year

                    # Display summary metrics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("📊 Total Expenses (Year)", f"₹{total_expenses:,.2f}")
                    with col2:
                        st.metric("📅 Year", current_year)
                    with col3:
                        highest_month = df.loc[df["Total"].idxmax(), "Month"]
                        st.metric("🔝 Top Month", highest_month)

                    # Bar chart for month-wise expenses
                    st.subheader("📈 Expense Breakdown by Month")
                    st.bar_chart(df.set_index("Month")["Total"], use_container_width=True)

                    # Detailed table
                    st.subheader("📋 Detailed Monthly Summary")
                    display_df = df.copy()
                    display_df["Total"] = display_df["Total"].apply(lambda x: f"₹{x:,.2f}")
                    display_df["Percentage"] = display_df["Percentage"].apply(lambda x: f"{x:.2f}%")

                    st.table(display_df.reset_index(drop=True))

                else:
                    st.warning(f"⚠️ No expenses found for the current year")

            else:
                st.error(f"❌ Failed to fetch analytics: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to backend server. Please ensure the FastAPI server is running on http://localhost:8000")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")