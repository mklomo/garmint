"""
Garmint - Very Simplified Multi-Page Streamlit App
For High School Students Learning Python + Streamlit
"""

import streamlit as st

st.set_page_config(
    page_title="Garmint",
    page_icon="♻️",
    layout="wide"
)

# ====================== FORCE RESET IF BROKEN ======================
# This fixes the "method" error by resetting items if it's not a list
if "items" not in st.session_state or not isinstance(st.session_state.get("items"), list):
    st.session_state.items = [
        {
            "name": "Blue Denim Jeans",
            "size": "M",
            "condition": "Good",
            "price": "Free",
            "description": "Lightly used men's jeans. Good condition."
        },
        {
            "name": "Red Hoodie",
            "size": "L",
            "condition": "Like New",
            "price": "$12",
            "description": "Warm red hoodie. Barely worn."
        },
        {
            "name": "White Sneakers",
            "size": "9",
            "condition": "Good",
            "price": "$25",
            "description": "Clean white sneakers, size 9."
        },
        {
            "name": "Black Winter Jacket",
            "size": "XL",
            "condition": "Good",
            "price": "Free",
            "description": "Warm black winter jacket."
        },
        {
            "name": "Floral Summer Dress",
            "size": "S",
            "condition": "Like New",
            "price": "$18",
            "description": "Beautiful floral dress, size small."
        }
    ]
# =======================================================================

# Other session state variables
if "user_role" not in st.session_state:
    st.session_state.user_role = None

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "profile" not in st.session_state:
    st.session_state.profile = {}

if "my_purchases" not in st.session_state:
    st.session_state.my_purchases = []

# ====================== SIDEBAR ======================
st.sidebar.title("Garmint ♻️")
st.sidebar.markdown("**Give your clothes a second life**")
st.sidebar.divider()
st.sidebar.caption("Built with Streamlit for teaching Python")

# ====================== MAIN PAGE ======================
st.title("♻️ Welcome to Garmint")
st.subheader("Give your clothes a second life.")

st.markdown("""
This simple app helps people **sell, buy, or donate** clothes instead of throwing them away.

### How to use:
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