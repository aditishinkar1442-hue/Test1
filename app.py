import streamlit as st

st.set_page_config(page_title="Simple Interest Calculator", page_icon="💰")

st.title("💰 Simple Interest Calculator")

st.write("Calculate Simple Interest quickly using this mini app.")

# Inputs
principal = st.number_input("Enter Principal Amount (P)", min_value=0.0, format="%.2f")
rate = st.number_input("Enter Rate of Interest (R) per annum (%)", min_value=0.0, format="%.2f")
time = st.number_input("Enter Time (T) in years", min_value=0.0, format="%.2f")

if st.button("Calculate Interest"):
    simple_interest = (principal * rate * time) / 100
    total_amount = principal + simple_interest

    st.success(f"Simple Interest: ₹{simple_interest:.2f}")
    st.info(f"Total Amount after {time} years: ₹{total_amount:.2f}")
