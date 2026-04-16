import streamlit as st

# Check login status
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Please log in from the Home page.")
    st.stop()

def calculate_tax(income, regime):
    """Calculate tax based on income and regime"""
    if income <= 0:
        return 0
    
    # Tax slabs: (limit, rate, cumulative_tax)
    if regime == "Old":
        slabs = [(250000, 0), (500000, 0.05), (1000000, 0.2), (float('inf'), 0.3)]
        base_taxes = [0, 0, 12500, 112500]
    else:  # New regime
        slabs = [(250000, 0), (500000, 0.05), (750000, 0.1), (1000000, 0.15), 
                (1250000, 0.2), (1500000, 0.25), (float('inf'), 0.3)]
        base_taxes = [0, 0, 12500, 37500, 75000, 125000, 187500]
    
    tax = 0
    prev_limit = 0
    
    for i, (limit, rate) in enumerate(slabs):
        if income <= limit:
            tax = base_taxes[i] + (income - prev_limit) * rate
            break
        prev_limit = limit
    
    return tax

# UI
st.title("🧾 Income Tax Calculator")
st.write("Calculate your income tax under Old or New tax regime.")

col1, col2 = st.columns(2)
with col1:
    income = st.number_input("Annual Taxable Income (₹)", min_value=0.0, step=1000.0)
with col2:
    regime = st.radio("Tax Regime", ["Old", "New"])

if st.button("Calculate Tax", type="primary"):
    if income > 0:
        tax = calculate_tax(income, regime)
        st.success(f"**Estimated Tax: ₹{tax:,.2f}**")
        st.info(f"Effective Tax Rate: {(tax/income)*100:.2f}%")
    else:
        st.warning("Please enter a valid income amount.")