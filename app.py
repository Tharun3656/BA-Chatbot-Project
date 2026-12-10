
import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(
    page_title="Customer Feedback Chatbot",
    page_icon="🛍️"
)

st.title("🛍️ Customer Feedback Chatbot")
st.write(
    "Welcome! Help us understand your online shopping "
    "experience by answering these questions."
)

st.info("Your responses are anonymous and will be used for an academic Business Analytics project.")

with st.form("customer_survey"):

    st.subheader("Let's get to know your shopping habits")

    age = st.selectbox(
        "1. What is your age group?",
        ["18-25", "26-35", "36-45", "46 and above"]
    )

    platform = st.selectbox(
        "2. Which online shopping platform do you use most?",
        ["Amazon", "Flipkart", "Myntra", "Meesho", "Others"]
    )

    frequency = st.selectbox(
        "3. How frequently do you shop online?",
        ["Weekly", "Monthly", "Occasionally", "Rarely"]
    )

    quality = st.slider(
        "4. How satisfied are you with product quality?",
        1, 5, 3
    )

    delivery = st.slider(
        "5. How satisfied are you with delivery speed?",
        1, 5, 3
    )

    pricing = st.slider(
        "6. How satisfied are you with product pricing?",
        1, 5, 3
    )

    issues = st.radio(
        "7. Have you experienced delivery issues?",
        ["Yes", "No"]
    )

    factor = st.selectbox(
        "8. What influences your purchasing decisions the most?",
        ["Price", "Product Quality", "Discounts",
         "Brand Reputation", "Customer Reviews"]
    )

    recommend = st.radio(
        "9. Would you recommend your preferred platform to others?",
        ["Yes", "No", "Maybe"]
    )

    improvement = st.text_area(
        "10. What improvements would you suggest?"
    )

    submitted = st.form_submit_button("Submit Response")

if submitted:

    if not improvement.strip():
        st.warning("Please enter your improvement suggestion.")
    else:
        file_name = "customer_responses.xlsx"

        response = {
            "Respondent ID": "",
            "Date and Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Age Group": age,
            "Platform": platform,
            "Shopping Frequency": frequency,
            "Product Quality Rating": quality,
            "Delivery Speed Rating": delivery,
            "Pricing Satisfaction": pricing,
            "Delivery Issues": issues,
            "Purchase Factor": factor,
            "Recommendation": recommend,
            "Improvement Suggestion": improvement
        }

        if os.path.exists(file_name):
            df = pd.read_excel(file_name)
        else:
            df = pd.DataFrame()

        response["Respondent ID"] = f"R{len(df) + 1:03d}"

        df = pd.concat(
            [df, pd.DataFrame([response])],
            ignore_index=True
        )

        df.to_excel(file_name, index=False)

        st.success("Thank you! Your response has been recorded.")

        st.write(f"Response ID: {response['Respondent ID']}")
        st.write(f"Total responses collected: {len(df)}")

