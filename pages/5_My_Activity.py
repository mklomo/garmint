import streamlit as st

st.title("📋 My Activity")
st.markdown("See everything you've done on Garmint.")

st.subheader("Items You Have Listed")
if st.session_state.items:
    for item in st.session_state.items:
        st.write(f"- **{item['name']}** ({item['price']})")
else:
    st.info("You haven't listed any items yet.")

st.divider()

st.subheader("Items You Have Requested / Bought")
if st.session_state.my_purchases:
    for item in st.session_state.my_purchases:
        st.write(f"- **{item['name']}**")
else:
    st.info("You haven't requested or bought any items yet.")

st.divider()

st.subheader("Your Profile")
if st.session_state.profile:
    st.write(f"**Name:** {st.session_state.profile.get('name', 'Not set')}")
    st.write(f"**Location:** {st.session_state.profile.get('location', 'Not set')}")
else:
    st.info("No profile saved yet.")