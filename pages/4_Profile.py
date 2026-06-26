import streamlit as st

st.title("👤 My Profile")
st.markdown("Tell us a bit about yourself and how you want to use Garmint.")

with st.form("profile_form"):
    name = st.text_input("Your Name", value=st.session_state.profile.get("name", ""))
    location = st.text_input("Your Neighborhood / City", value=st.session_state.profile.get("location", ""))
    
    actions = st.multiselect(
        "What do you usually do?",
        ["Sell clothes", "Donate clothes", "Buy second-hand clothes", "Looking for free clothes"],
        default=st.session_state.profile.get("actions", [])
    )
    
    bio = st.text_area("Short Bio (optional)", value=st.session_state.profile.get("bio", ""))
    
    submitted = st.form_submit_button("Save Profile")

    if submitted:
        st.session_state.profile = {
            "name": name,
            "location": location,
            "actions": actions,
            "bio": bio
        }
        st.success("Profile saved successfully!")
        st.balloons()

st.divider()

if st.session_state.profile:
    st.subheader("Your Saved Profile")
    st.write(f"**Name:** {st.session_state.profile.get('name', 'Not set')}")
    st.write(f"**Location:** {st.session_state.profile.get('location', 'Not set')}")
    st.write(f"**What you do:** {', '.join(st.session_state.profile.get('actions', []))}")
    if st.session_state.profile.get("bio"):
        st.write(f"**Bio:** {st.session_state.profile['bio']}")
else:
    st.info("No profile saved yet. Fill out the form above.")