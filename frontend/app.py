import streamlit as st
import requests
import pandas as pd

# FastAPI backend URL
BACKEND_URL = "http://localhost:8000"

st.title("🛒 Shop Management System")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose a page", ["Client - Create Item", "View All Items", "Shopkeeper - Manage Products"])

if page == "Client - Create Item":
    st.subheader("Create New Item")
    
    with st.form("create_item_form"):
        name = st.text_input("Item Name")
        price = st.number_input("Price", min_value=0.0, step=0.01)
        
        submitted = st.form_submit_button("Create Item")
        
        if submitted:
            if not name or not name.strip():
                st.error("Please enter an item name")
            else:
                payload = {
                    "name": name,
                    "price": price
                }
                
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/client/create-item",
                        json=payload,
                        timeout=5
                    )
                    
                    if response.ok:
                        st.success("Item created successfully! ✅")
                        data = response.json()
                        st.json(data)
                    else:
                        st.error(f"Failed to create item ❌ (status {response.status_code})")
                        st.text(response.text)
                        
                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {e}")

elif page == "View All Items":
    st.subheader("All Items")
    
    if st.button("Refresh Items"):
        try:
            response = requests.get(f"{BACKEND_URL}/client/items", timeout=5)
            
            if response.ok:
                data = response.json()
                items = data.get("items", [])
                
                if items:
                    df = pd.DataFrame(items)
                    st.dataframe(df, use_container_width=True)
                    st.success(f"Found {len(items)} items")
                else:
                    st.info("No items found")
            else:
                st.error(f"Failed to fetch items (status {response.status_code})")
                
        except requests.exceptions.RequestException as e:
            st.error(f"Connection error: {e}")

elif page == "Shopkeeper - Manage Products":
    st.subheader("Shopkeeper Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Create Product**")
        with st.form("create_product_form"):
            prod_name = st.text_input("Product Name")
            prod_price = st.number_input("Product Price", min_value=0.0, step=0.01)
            prod_quantity = st.number_input("Quantity", min_value=0, step=1)
            
            create_submitted = st.form_submit_button("Create Product")
            
            if create_submitted:
                if not prod_name or not prod_name.strip():
                    st.error("Please enter a product name")
                else:
                    payload = {
                        "name": prod_name,
                        "price": prod_price,
                        "quantity": prod_quantity
                    }
                    
                    try:
                        response = requests.post(
                            f"{BACKEND_URL}/shopkeeper/products",
                            json=payload,
                            timeout=5
                        )
                        
                        if response.ok:
                            st.success("Product created successfully! ✅")
                            data = response.json()
                            st.json(data)
                        else:
                            st.error(f"Failed to create product ❌")
                            st.text(response.text)
                            
                    except requests.exceptions.RequestException as e:
                        st.error(f"Connection error: {e}")
    
    with col2:
        st.write("**All Products**")
        if st.button("Load Products"):
            try:
                response = requests.get(f"{BACKEND_URL}/shopkeeper/products", timeout=5)
                
                if response.ok:
                    data = response.json()
                    products = data.get("products", [])
                    
                    if products:
                        for product in products:
                            with st.expander(f"{product['name']} - ${product['price']}"):
                                st.write(f"ID: {product['id']}")
                                st.write(f"Price: ${product['price']}")
                                
                                if st.button(f"Delete", key=f"delete_{product['id']}"):
                                    try:
                                        del_response = requests.delete(
                                            f"{BACKEND_URL}/shopkeeper/products/{product['id']}",
                                            timeout=5
                                        )
                                        if del_response.ok:
                                            st.success("Product deleted!")
                                            st.experimental_rerun()
                                        else:
                                            st.error("Failed to delete product")
                                    except requests.exceptions.RequestException as e:
                                        st.error(f"Delete error: {e}")
                    else:
                        st.info("No products found")
                else:
                    st.error("Failed to fetch products")
                    
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")

# Footer
st.markdown("---")
st.markdown("**Shop Management System** - FastAPI + Streamlit")