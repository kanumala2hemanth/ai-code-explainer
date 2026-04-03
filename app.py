import streamlit as st
import requests
st.markdown(
    "<h4 style='text-align: right;'>👤 Hemanth</h4>",
    unsafe_allow_html=True
)
st.title("AI Code Explainer")

code = st.text_area("Enter your code:")

if st.button("Explain Code"):
    if code.strip() == "":
        st.warning("Enter code first")
    else:
        try:
            url = "http://127.0.0.1:8000/explain"

            response = requests.post(url, json={"code": code})

            if response.status_code == 200:
                data = response.json()
                st.success("✅ Connected to backend!")
                st.write(data["explanation"])
            else:
                st.error(f"❌ Backend error: {response.status_code}")

        except Exception as e:
            st.error(f"❌ Connection error: {e}")