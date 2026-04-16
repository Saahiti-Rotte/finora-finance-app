import streamlit as st
import pandas as pd
import json # To handle JSON-like strings in eligibility_criteria and rewards_rate_details
from datetime import datetime

# --- 1. Credit Card Database (Sample Data) ---
# This DataFrame mimics the schema discussed in the design document.
# In a real system, this would be fetched from a database.

# Using a list of dictionaries to create the DataFrame
sample_card_data = [
    {
        "card_id": "cc_001",
        "bank_name": "HDFC Bank",
        "card_name": "HDFC Regalia",
        "card_type": "Rewards",
        "annual_fee": 2500.00,
        "joining_fee": 2500.00,
        "fee_waiver_condition": "Spend 300000 in a year",
        "min_income_monthly": 70000.00,
        "min_cibil_score": 750,
        "eligibility_criteria": {"age_min": 21, "employment_types": ["Salaried"]},
        "benefits_categories": ["Travel", "Dining", "International", "Online Shopping", "Fuel"],
        "rewards_rate_general": 0.01, # 1% equivalent
        "rewards_rate_details": {"Travel": "5x", "Dining": "2x", "Online Shopping": "3x"},
        "lounge_access": True,
        "fuel_surcharge_waiver": True,
        "forex_markup": 0.02,
        "link_to_apply": "https://www.example.com/regalia",
        "last_updated": "2025-06-26",
        "card_image_url": "https://placehold.co/100x60/3498db/ffffff?text=Regalia",
        "customer_reviews_avg_rating": 4.2,
        "customer_reviews_count": 150
    },
    {
        "card_id": "cc_002",
        "bank_name": "Axis Bank",
        "card_name": "Axis Magnus",
        "card_type": "Travel",
        "annual_fee": 12500.00,
        "joining_fee": 12500.00,
        "fee_waiver_condition": "Spend 25 Lakhs in a year",
        "min_income_monthly": 150000.00,
        "min_cibil_score": 770,
        "eligibility_criteria": {"age_min": 21, "employment_types": ["Salaried", "Self-employed"]},
        "benefits_categories": ["Travel", "International", "Dining", "Luxury"],
        "rewards_rate_general": 0.012, # 1.2% equivalent
        "rewards_rate_details": {"Travel": "7x", "International": "5x"},
        "lounge_access": True,
        "fuel_surcharge_waiver": False,
        "forex_markup": 0.015,
        "link_to_apply": "https://www.example.com/magnus",
        "last_updated": "2025-06-25",
        "card_image_url": "https://placehold.co/100x60/f39c12/ffffff?text=Magnus",
        "customer_reviews_avg_rating": 4.5,
        "customer_reviews_count": 80
    },
    {
        "card_id": "cc_003",
        "bank_name": "SBI Card",
        "card_name": "SBI SimplyCLICK",
        "card_type": "Online Shopping",
        "annual_fee": 499.00,
        "joining_fee": 499.00,
        "fee_waiver_condition": "Spend 100000 in a year",
        "min_income_monthly": 20000.00,
        "min_cibil_score": 700,
        "eligibility_criteria": {"age_min": 18, "employment_types": ["Salaried", "Student"]},
        "benefits_categories": ["Online Shopping", "Rewards", "Entertainment"],
        "rewards_rate_general": 0.005, # 0.5% equivalent
        "rewards_rate_details": {"Online Shopping": "10x"},
        "lounge_access": False,
        "fuel_surcharge_waiver": True,
        "forex_markup": 0.035,
        "link_to_apply": "https://www.example.com/simplyclick",
        "last_updated": "2025-06-20",
        "card_image_url": "https://placehold.co/100x60/27ae60/ffffff?text=SimplyCLICK",
        "customer_reviews_avg_rating": 3.8,
        "customer_reviews_count": 200
    },
    {
        "card_id": "cc_004",
        "bank_name": "ICICI Bank",
        "card_name": "ICICI Amazon Pay",
        "card_type": "Cashback",
        "annual_fee": 0.00,
        "joining_fee": 0.00,
        "fee_waiver_condition": "None",
        "min_income_monthly": 15000.00,
        "min_cibil_score": 720,
        "eligibility_criteria": {"age_min": 18, "employment_types": ["Salaried", "Self-employed"]},
        "benefits_categories": ["Cashback", "Online Shopping", "Groceries", "Utility Bills"],
        "rewards_rate_general": 0.01, # 1% cashback on general
        "rewards_rate_details": {"Amazon": "5% (Prime), 3% (Non-Prime)", "Utility Bills": "2%"},
        "lounge_access": False,
        "fuel_surcharge_waiver": False,
        "forex_markup": 0.035,
        "link_to_apply": "https://www.example.com/amazonpay",
        "last_updated": "2025-06-24",
        "card_image_url": "https://placehold.co/100x60/e74c3c/ffffff?text=AmazonPay",
        "customer_reviews_avg_rating": 4.6,
        "customer_reviews_count": 300
    },
    {
        "card_id": "cc_005",
        "bank_name": "Kotak Mahindra Bank",
        "card_name": "Kotak White",
        "card_type": "Lifestyle",
        "annual_fee": 1000.00,
        "joining_fee": 1000.00,
        "fee_waiver_condition": "Spend 200000 in a year",
        "min_income_monthly": 40000.00,
        "min_cibil_score": 730,
        "eligibility_criteria": {"age_min": 21, "employment_types": ["Salaried", "Self-employed"]},
        "benefits_categories": ["Dining", "Entertainment", "Lifestyle", "Shopping"],
        "rewards_rate_general": 0.0075, # 0.75% equivalent
        "rewards_rate_details": {"Dining": "2x", "Entertainment": "2x"},
        "lounge_access": True,
        "fuel_surcharge_waiver": True,
        "forex_markup": 0.025,
        "link_to_apply": "https://www.example.com/kotakwhite",
        "last_updated": "2025-06-18",
        "card_image_url": "https://placehold.co/100x60/8e44ad/ffffff?text=KotakWhite",
        "customer_reviews_avg_rating": 4.0,
        "customer_reviews_count": 90
    },
    {
        "card_id": "cc_006",
        "bank_name": "IDFC FIRST Bank",
        "card_name": "IDFC FIRST Millennia",
        "card_type": "Rewards",
        "annual_fee": 0.00,
        "joining_fee": 0.00,
        "fee_waiver_condition": "None",
        "min_income_monthly": 25000.00,
        "min_cibil_score": 700,
        "eligibility_criteria": {"age_min": 18, "employment_types": ["Salaried", "Self-employed", "Student"]},
        "benefits_categories": ["Online Shopping", "Dining", "Movies", "Utility Bills", "Rewards"],
        "rewards_rate_general": 0.01, # 1% equivalent
        "rewards_rate_details": {"Online Shopping": "6x", "Birthday": "10x", "Monthly Spend over 20k": "10x"},
        "lounge_access": True, # 4 visits/quarter
        "fuel_surcharge_waiver": True,
        "forex_markup": 0.0199, # Low forex
        "link_to_apply": "https://www.example.com/idfcfirstmillennia",
        "last_updated": "2025-06-23",
        "card_image_url": "https://placehold.co/100x60/2c3e50/ffffff?text=Millennia",
        "customer_reviews_avg_rating": 4.3,
        "customer_reviews_count": 120
    }
]

# Convert to DataFrame
df_cards = pd.DataFrame(sample_card_data)

# Ensure certain fields are in the correct format for logic
# Convert JSON strings to Python dicts for eligibility_criteria and rewards_rate_details
# This is important if you were loading from CSV where they'd be strings.
# For this hardcoded list, they are already dicts, but this is a good practice for robustness.
df_cards['eligibility_criteria'] = df_cards['eligibility_criteria'].apply(lambda x: json.loads(x) if isinstance(x, str) else x)
df_cards['rewards_rate_details'] = df_cards['rewards_rate_details'].apply(lambda x: json.loads(x) if isinstance(x, str) else x)


# --- 2. Recommendation Logic Functions ---

# Define weights for scoring criteria
# These can be tuned based on user feedback or business goals
WEIGHTS = {
    "spending_match": 0.4,
    "high_reward_bonus": 0.1,
    "lounge_access": 0.15,
    "fuel_waiver": 0.1,
    "forex_low": 0.1,
    "no_annual_fee": 0.05,
    "customer_rating": 0.05,
    "general_reward_rate": 0.05,
    "bonus_for_no_joining_fee": 0.03
}

def filter_eligible_cards(user_profile: dict, all_cards_df: pd.DataFrame) -> pd.DataFrame:
    """
    Filters credit cards based on hard eligibility criteria (income, credit score, age, employment).
    """
    eligible_cards = []
    for _, card in all_cards_df.iterrows():
        # Income check
        if user_profile['income_monthly'] < card['min_income_monthly']:
            continue
        
        # Credit score check
        if user_profile['credit_score'] < card['min_cibil_score']:
            continue
        
        # Age check
        if user_profile['age'] < card['eligibility_criteria'].get('age_min', 0):
            continue
        
        # Employment type check
        required_employment_types = card['eligibility_criteria'].get('employment_types')
        if required_employment_types and user_profile['employment_type'] not in required_employment_types:
            continue
        
        # Add card if all checks pass
        eligible_cards.append(card)
    
    return pd.DataFrame(eligible_cards)

def score_cards(eligible_cards_df: pd.DataFrame, user_profile: dict) -> pd.DataFrame:
    """
    Scores eligible cards based on user preferences using a weighted system.
    """
    # Define all expected columns for the output DataFrame early
    # This ensures that even if no cards are eligible, the DataFrame has the correct schema
    expected_output_columns = [
        "card_id", "bank_name", "card_name", "card_type", "annual_fee",
        "joining_fee", "benefits_categories", "rewards_rate_details",
        "lounge_access", "fuel_surcharge_waiver", "forex_markup",
        "link_to_apply", "customer_reviews_avg_rating", "score",
        "explanation", "rewards_rate_general",
        "card_image_url", # Added card_image_url here
        "customer_reviews_count" # Added customer_reviews_count here
    ]

    if eligible_cards_df.empty:
        # Return an empty DataFrame with all expected columns
        return pd.DataFrame(columns=expected_output_columns)

    scored_cards_data = []

    for _, card in eligible_cards_df.iterrows():
        score = 0.0
        explanation_points = []

        # 1. Spending Preferences Match (Higher weight)
        for user_pref_category in user_profile['spending_preferences']:
            if user_pref_category in card['benefits_categories']:
                score += WEIGHTS["spending_match"]
                explanation_points.append(f"High relevance to your '{user_pref_category}' spending.")
                
                # Further granular scoring based on rewards_rate_details
                # This is a simplified check, can be more sophisticated
                if card['rewards_rate_details'] and user_pref_category in card['rewards_rate_details']:
                    # Example: if rewards_rate_details mentions 'x' points, give bonus
                    if 'x' in str(card['rewards_rate_details'][user_pref_category]).lower():
                        score += WEIGHTS["high_reward_bonus"]
                        explanation_points.append(f"Offers accelerated rewards ({card['rewards_rate_details'][user_pref_category]}) on '{user_pref_category}'.")
                    elif '%' in str(card['rewards_rate_details'][user_pref_category]).lower() and float(str(card['rewards_rate_details'][user_pref_category]).replace('%', '')) >= 3:
                         score += WEIGHTS["high_reward_bonus"]
                         explanation_points.append(f"Offers high cashback ({card['rewards_rate_details'][user_pref_category]}) on '{user_pref_category}'.")


        # 2. Preferred Card Benefits Match (Medium weight)
        for user_desired_benefit in user_profile['preferred_card_benefits']:
            if user_desired_benefit == "Airport Lounge Access" and card['lounge_access']:
                score += WEIGHTS["lounge_access"]
                explanation_points.append("Includes Airport Lounge Access, a preferred benefit.")
            elif user_desired_benefit == "Fuel Surcharge Waiver" and card['fuel_surcharge_waiver']:
                score += WEIGHTS["fuel_waiver"]
                explanation_points.append("Provides Fuel Surcharge Waiver, a preferred benefit.")
            elif user_desired_benefit == "Low Forex Markup" and card['forex_markup'] < 0.02: # Arbitrary low threshold
                score += WEIGHTS["forex_low"]
                explanation_points.append("Features a low Forex Markup, beneficial for international spends.")
            # Add more benefit matching logic here as per schema

        # 3. Fee Consideration (Negative or positive weight)
        if card['annual_fee'] == 0:
            score += WEIGHTS["no_annual_fee"]
            explanation_points.append("Zero Annual Fee card.")
        elif card['annual_fee'] > 0 and user_profile['annual_spend'] < 300000: # Example condition for fee impact
            # This is a simplification; a full fee waiver logic is more complex
            pass # No penalty unless user is very fee sensitive AND won't meet waiver

        if card['joining_fee'] == 0:
            score += WEIGHTS["bonus_for_no_joining_fee"]
            explanation_points.append("No Joining Fee card.")
        
        # 4. General Reward Rate (Small positive weight)
        score += card['rewards_rate_general'] * (WEIGHTS["general_reward_rate"] * 10) # Multiply to make it significant

        # 5. Customer Reviews (Optional, small positive weight)
        if pd.notna(card['customer_reviews_avg_rating']) and card['customer_reviews_avg_rating'] >= 4.0:
            score += card['customer_reviews_avg_rating'] * WEIGHTS["customer_rating"]
            explanation_points.append(f"Highly rated by existing customers ({card['customer_reviews_avg_rating']}/5).")

        # Income Eligibility (already filtered, but can be part of explanation)
        explanation_points.append(f"Your monthly income (₹{user_profile['income_monthly']:,}) meets the minimum requirement.")
        explanation_points.append(f"Your CIBIL score ({user_profile['credit_score']}) meets the minimum requirement.")


        scored_cards_data.append({
            "card_id": card['card_id'],
            "bank_name": card['bank_name'],
            "card_name": card['card_name'],
            "card_type": card['card_type'],
            "annual_fee": card['annual_fee'],
            "joining_fee": card['joining_fee'],
            "benefits_categories": card['benefits_categories'],
            "rewards_rate_details": card['rewards_rate_details'],
            "lounge_access": card['lounge_access'],
            "fuel_surcharge_waiver": card['fuel_surcharge_waiver'],
            "forex_markup": card['forex_markup'],
            "link_to_apply": card['link_to_apply'],
            "customer_reviews_avg_rating": card['customer_reviews_avg_rating'],
            "score": round(score, 2),
            "explanation": " ".join(explanation_points),
            "rewards_rate_general": card['rewards_rate_general'],
            "card_image_url": card['card_image_url'],
            "customer_reviews_count": card['customer_reviews_count'] # Added this line
        })

    scored_df = pd.DataFrame(scored_cards_data)
    # Ensure all expected columns are present, even if some values are NaN
    # This might not be strictly necessary if all paths fill all columns,
    # but provides robustness.
    for col in expected_output_columns:
        if col not in scored_df.columns:
            scored_df[col] = pd.NA # Or None, or a default value

    # Sort by score in descending order
    return scored_df.sort_values(by="score", ascending=False).reset_index(drop=True)


# --- 3. Streamlit UI Components ---

st.set_page_config(page_title="Intelligent Credit Card Recommender", layout="wide")

st.title("💳 Intelligent Credit Card Recommendation System")
st.markdown("Discover the best credit cards tailored to your financial profile and lifestyle.")

with st.sidebar:
    st.header("Your Profile Input")
    st.info("Fill in your details to get personalized credit card recommendations.")

    # User Input Parameters
    with st.form("user_profile_form"):
        st.subheader("Personal Details")
        user_age = st.slider("Your Age", 18, 80, 25)
        user_employment_type = st.selectbox(
            "Employment Type",
            ["Salaried", "Self-employed", "Student", "Retired", "Other"]
        )
        user_city = st.text_input("Your City (Optional, for regional offers)", "Mumbai")

        st.subheader("Financial Details")
        user_income_monthly = st.number_input(
            "Average Monthly Income (₹)",
            min_value=0, value=30000, step=5000
        )
        user_annual_spend = st.number_input(
            "Estimated Annual Spending (₹) (For fee waiver checks)",
            min_value=0, value=200000, step=10000
        )
        user_credit_score = st.slider(
            "Your Estimated Credit Score (e.g., CIBIL)",
            300, 900, 750, help="Higher score means better eligibility."
        )

        st.subheader("Spending & Benefit Preferences")
        spending_options = [
            "Travel", "Fuel", "Dining", "Online Shopping",
            "Offline Shopping", "Groceries", "Utility Bills",
            "Entertainment", "Health", "Education", "Other"
        ]
        user_spending_preferences = st.multiselect(
            "Where do you spend the most?",
            options=spending_options,
            default=["Online Shopping", "Groceries"]
        )

        benefits_options = [
            "Rewards", "Cashback", "Travel Miles", "Airport Lounge Access",
            "Concierge Services", "Purchase Protection", "EMI Options",
            "Discounts on specific brands/merchants", "Balance Transfer",
            "Low Forex Markup", "Fuel Surcharge Waiver"
        ]
        user_preferred_benefits = st.multiselect(
            "What benefits are most important to you?",
            options=benefits_options,
            default=["Cashback", "Rewards", "Airport Lounge Access"]
        )

        submitted = st.form_submit_button("Get Card Recommendations")

# --- 4. Display Recommendations ---

if submitted:
    user_profile = {
        "age": user_age,
        "employment_type": user_employment_type,
        "city": user_city,
        "income_monthly": user_income_monthly,
        "annual_spend": user_annual_spend,
        "credit_score": user_credit_score,
        "spending_preferences": user_spending_preferences,
        "preferred_card_benefits": user_preferred_benefits
    }

    st.header("✨ Your Personalized Credit Card Recommendations")
    
    # Filter and Score Cards
    eligible_cards = filter_eligible_cards(user_profile, df_cards)
    recommended_cards_df = score_cards(eligible_cards, user_profile)

    if recommended_cards_df.empty:
        st.warning("No credit cards match your criteria. Please adjust your input parameters (e.g., lower income, credit score, or broaden preferences).")
    else:
        st.success(f"Found {len(recommended_cards_df)} suitable cards for you!")

        # Interactive Card Comparison Table
        st.subheader("Compare Recommended Cards")
        
        # Select columns for comparison table
        comparison_cols = [
            "card_name", "bank_name", "card_type", "annual_fee", "joining_fee",
            "lounge_access",
            "fuel_surcharge_waiver", "forex_markup", "customer_reviews_avg_rating",
            "rewards_rate_general"
        ]
        
        # Create a display DataFrame for comparison
        df_display_comparison = recommended_cards_df[comparison_cols].copy()
        df_display_comparison.columns = [col.replace('_', ' ').title() for col in comparison_cols]
        df_display_comparison = df_display_comparison.rename(columns={
            'Lounge Access': 'Lounge Access ✈️',
            'Fuel Surcharge Waiver': 'Fuel Waiver ⛽',
            'Forex Markup': 'Forex Markup (%)',
            'Customer Reviews Avg Rating': 'Avg Rating ⭐',
            'Rewards Rate General': 'General Rewards (%)'
        })
        
        # Apply formatting
        df_display_comparison['Annual Fee'] = df_display_comparison['Annual Fee'].apply(lambda x: f"₹{x:,.0f}")
        df_display_comparison['Joining Fee'] = df_display_comparison['Joining Fee'].apply(lambda x: f"₹{x:,.0f}")
        df_display_comparison['Forex Markup (%)'] = df_display_comparison['Forex Markup (%)'].apply(lambda x: f"{x*100:.2f}%")
        df_display_comparison['General Rewards (%)'] = df_display_comparison['General Rewards (%)'].apply(lambda x: f"{x*100:.2f}%")


        st.dataframe(df_display_comparison, use_container_width=True)

        st.markdown("---")
        st.subheader("Detailed Recommendations:")

        for index, card in recommended_cards_df.iterrows():
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(card['card_image_url'], caption=card['card_name'], width=150)
            with col2:
                st.markdown(f"### {index + 1}. {card['card_name']} (by {card['bank_name']})")
                st.markdown(f"**Type:** {card['card_type']}")
                st.markdown(f"**Annual Fee:** ₹{card['annual_fee']:,.2f} | **Joining Fee:** ₹{card['joining_fee']:,.2f}")
                
                benefits_str = ", ".join(card['benefits_categories'])
                st.markdown(f"**Key Benefit Areas:** {benefits_str}")
                
                st.markdown("**Special Features:**")
                if card['lounge_access']:
                    st.write(" - ✈️ Airport Lounge Access")
                if card['fuel_surcharge_waiver']:
                    st.write(" - ⛽ Fuel Surcharge Waiver")
                if card['forex_markup'] < 0.02: # Example for "Low Forex"
                    st.write(f" - 🌍 Low Forex Markup ({card['forex_markup']*100:.2f}%)")
                
                # Display detailed rewards if available
                if card['rewards_rate_details']:
                    st.write("**Detailed Rewards:**")
                    for k, v in card['rewards_rate_details'].items():
                        st.write(f" - {k}: {v}")

                if pd.notna(card['customer_reviews_avg_rating']):
                    st.write(f"**Customer Rating:** {card['customer_reviews_avg_rating']}/5 ⭐ ({card['customer_reviews_count']} reviews)")
                
                st.markdown(f"**Relevance Score:** `{card['score']:.2f}` (Higher is better)")
                
                with st.expander("Why this card was suggested for you:"):
                    st.write(card['explanation'])

                st.link_button(f"Apply for {card['card_name']}", card['link_to_apply'])
                st.markdown("---")

else:
    st.info("Please fill out your profile in the sidebar and click 'Get Card Recommendations' to begin!")

st.markdown("---")
st.caption("""
Disclaimer: This system provides recommendations based on a simplified model and sample data.
Actual eligibility and benefits may vary. Always verify details with the bank before applying.
This is not financial advice.
""")
