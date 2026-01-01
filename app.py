import streamlit as st
from core.planner import generate_plan
from core.formatter import format_itinerary
from utils.parsers import extract_outskirts_km

st.set_page_config(page_title="Travello Buddy", layout="wide")
st.title("✈️ Travello Buddy – Smart AI Travel Planner")

city = st.text_input("Destination City")
interests_raw = st.text_input("Interests (comma-separated)")
days = st.number_input("Number of Days", min_value=1, value=3)
adults = st.number_input("Adults", min_value=1, value=1)
children = st.number_input("Children", min_value=0, value=0)
experience = st.selectbox("Experience Level", ["Basic", "Premium", "Luxury"])
budget = st.number_input("Total Budget (INR)", min_value=1000, value=10000)

if st.button("Generate Itinerary"):
    interests = [i.strip() for i in interests_raw.split(",") if i.strip()]
    outskirts_km = extract_outskirts_km(interests)

    payload = {
        "city": city,
        "days": days,
        "adults": adults,
        "children": children,
        "experience": experience,
        "budget": budget,
        "interests": interests,
        "outskirts_km": outskirts_km
    }

    plan = generate_plan(payload)

    if plan["status"] != "OK":
        st.error(plan["summary"])
    else:
        st.markdown(format_itinerary(plan))
