import streamlit as st
from openai import OpenAI

# Enter your OpenAI API Key
client = OpenAI(api_key="YOUR_API_KEY")

st.title("AI Tourism, Travel & Hospitality Agent")

destination = st.text_input("Enter Destination")
days = st.number_input("Number of Days", min_value=1, max_value=30, value=3)
budget = st.selectbox("Budget", ["Low", "Medium", "High"])

if st.button("Generate Travel Plan"):
    prompt = f"""
    Create a detailed travel itinerary for:
    Destination: {destination}
    Duration: {days} days
    Budget: {budget}

    Include:
    1. Places to visit
    2. Hotel recommendations
    3. Local food suggestions
    4. Transportation details
    5. Estimated daily cost
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system",
             "content": "You are an expert tourism and hospitality assistant."},
            {"role": "user",
             "content": prompt}
        ]
    )

    st.write(response.choices[0].message.content)
