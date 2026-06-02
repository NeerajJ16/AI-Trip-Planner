import streamlit as st
from datetime import date

from main import app


st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Planner")
st.markdown(
    "Plan trips using weather, attractions, hotels and AI."
)

with st.form("trip_form"):

    col1, col2 = st.columns(2)

    with col1:
        origin = st.text_input(
            "Origin",
            placeholder="Mumbai"
        )

        destination = st.text_input(
            "Destination",
            placeholder="Tokyo"
        )

        trip_date = st.date_input(
            "Trip Start Date",
            value=date.today()
        )

    with col2:
        days = st.number_input(
            "Days",
            min_value=1,
            value=5
        )

        people = st.number_input(
            "Travelers",
            min_value=1,
            value=1
        )

        budget = st.number_input(
            "Budget",
            min_value=1,
            value=2000
        )

    submitted = st.form_submit_button(
        "Generate Travel Plan"
    )

if submitted:

    with st.spinner(
        "Researching weather, hotels, attractions and creating itinerary..."
    ):

        result = app.invoke(
            {
                "origin": origin,
                "destination": destination,
                "days": int(days),
                "date": trip_date.strftime("%Y-%m-%d"),
                "people": int(people),
                "budget": int(budget),
                "itinerary": "",

                "origin_country": None,
                "dest_country": None,

                "home_currency": None,
                "dest_currency": None,

                "dest_lat": None,
                "dest_lon": None,

                "weather_summary": None,

                "hotel_options": None,

                "attractions": None,
            }
        )

    st.success("Trip Plan Ready!")

    st.markdown("## 📋 Itinerary")

    st.markdown(result["itinerary"])