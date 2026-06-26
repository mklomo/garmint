import streamlit as st

st.title("♻️ Welcome to Garmint")
st.subheader("Give your clothes a second life.")

st.markdown("""
This is a simple app that helps people **sell, buy, or donate** clothes instead of throwing them away.

### How to use this app:
1. Go to **Marketplace** to browse or list clothes
2. Check the **Donation Map** for drop-off locations
3. Create your **Profile**
4. See your activity in **My Activity**
""")

st.info("👈 Use the sidebar on the left to navigate between pages.")

st.divider()

st.header("Community Impact")
col1, col2, col3 = st.columns(3)
col1.metric("Items Listed", len(st.session_state.items))
col2.metric("Donations Made", "124")
col3.metric("Clothes Given New Life", "312")