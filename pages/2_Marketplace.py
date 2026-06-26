import streamlit as st

st.title("🛍️ Marketplace")
st.markdown("Browse clothes or list your own items to sell or donate.")

st.subheader("Available Items")

# Show listed items
if st.session_state.items:
    for item in st.session_state.items:
        with st.container(border=True):
            st.write(f"**{item['name']}** | Size: {item['size']} | Condition: {item['condition']}")
            st.write(f"Price: {item['price']} | {item['description']}")
            
            if st.button(f"Buy / Request this item", key=item['name']):
                st.session_state.my_purchases.append(item)
                st.success(f"You have requested/bought: {item['name']}")
else:
    st.info("No items listed yet. Be the first to upload one!")

st.divider()

st.subheader("List a New Item")

with st.form("upload_form"):
    name = st.text_input("Item Name")
    size = st.selectbox("Size", ["XS", "S", "M", "L", "XL", "Other"])
    condition = st.selectbox("Condition", ["New", "Like New", "Good", "Fair"])
    price = st.text_input("Price (or type 'Free' / 'Donate')", value="Free")
    description = st.text_area("Short Description")
    
    submitted = st.form_submit_button("List Item ♻️")

    if submitted and name:
        new_item = {
            "name": name,
            "size": size,
            "condition": condition,
            "price": price,
            "description": description
        }
        st.session_state.items.append(new_item)
        st.success(f"Item '{name}' has been listed!")
        st.balloons()