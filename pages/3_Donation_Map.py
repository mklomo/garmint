import streamlit as st
import pandas as pd

st.title("🗺️ Donation Locations")
st.markdown("Find places to drop off or pick up clothes.")

locations = [
    {"name": "Community Center", "address": "123 Main Street", "type": "Drop-off & Pickup", "hours": "Mon-Sat 9am-5pm"},
    {"name": "Public Library", "address": "45 Book Lane", "type": "Drop-off only", "hours": "Mon-Fri 10am-6pm"},
    {"name": "High School", "address": "78 Education Ave", "type": "Pickup available", "hours": "Weekends only"},
    {"name": "Church Hall", "address": "200 Faith Road", "type": "Drop-off & Pickup", "hours": "Tue & Thu 2pm-6pm"},
    {"name": "Recycling Center", "address": "500 Green Way", "type": "Drop-off only", "hours": "Daily 8am-4pm"},
]

df = pd.DataFrame(locations)
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()

st.subheader("Map View")
st.info("Simplified map view. Click markers in a real version for more details.")

map_data = pd.DataFrame({
    'lat': [39.95, 39.96, 39.94, 39.97, 39.93],
    'lon': [-75.16, -75.17, -75.15, -75.18, -75.14]
})
st.map(map_data, zoom=11)