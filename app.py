import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Late-Night Orders: Are They Making or Losing Money?")
st.caption("Data Analytics Project | 16 Weeks | 4 Cities")

# Key Performance Indicators
st.markdown("## 📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Delivered Orders", "316,981")
col2.metric("Night Orders", "29,343")
col3.metric("Night AOV", "₹475.08")
col4.metric("Night Contribution / Order", "-₹24.36")

st.divider()

# City Contribution Analysis
st.markdown("## 🏙️ Night Contribution per Order by City")

city_data = pd.DataFrame({
    "City": ["Bengaluru", "Mumbai", "Gurugram", "Hyderabad"],
    "Contribution": [-4.69, -12.34, -53.49, -54.67]
})

st.bar_chart(
    city_data,
    x="City",
    y="Contribution"
)

st.dataframe(city_data, hide_index=True, use_container_width=True)

st.divider()

# Night vs Day Analysis
st.markdown("## 🌞 Day vs 🌙 Night Performance")

comparison = pd.DataFrame({
    "Metric": ["Contribution per Order", "On-Time Delivery"],
    "Day": [94.88, 66.58],
    "Night": [-24.36, 80.31]
})

st.dataframe(comparison, hide_index=True, use_container_width=True)

st.divider()

# Business Recommendations
st.markdown("## 💡 Business Recommendations")

st.write("""
1. Avoid offering free delivery universally.
2. Improve night operations in Gurugram and Hyderabad.
3. Focus on increasing night average order value.
4. Monitor contribution per order and refund rates.
5. Use targeted promotions to encourage profitable repeat orders.
""")

st.success("Zippto Night Owl Analytics Dashboard")
