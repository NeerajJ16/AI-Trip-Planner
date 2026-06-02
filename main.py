import os

from typing import TypedDict, Optional
from datetime import datetime

from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama

from utils.dates import get_trip_end_date

from tools.geospace import geocode_city
from tools.currency import get_currency
from tools.weather import get_trip_weather
from tools.hotels import get_hotels
from tools.attractions import get_attractions

from dotenv import load_dotenv
load_dotenv()

MODEL = os.getenv("MODEL")

#____________________________________________
# Defining State
class TravelState(TypedDict):
    origin: str
    destination : str
    days: int
    date: str
    people: int
    budget: int
    itinerary: str

    origin_country: Optional[str]
    dest_country: Optional[str]

    home_currency: Optional[str]
    dest_currency: Optional[str]

    dest_lat: Optional[float]
    dest_lon: Optional[float]

    weather_summary: Optional[list]

    hotel_options: Optional[list]

    attractions: Optional[list]

#____________________________________________
#Calling Model
llm = ChatOllama(
    model=MODEL,
    temperature=0
)

#____________________________________________
#Creating First Node
def planner_node(state:TravelState):
    print("\nPlanner node is Running\n")
    return state

#____________________________________________
# Creating Validation Node
def validate_node(state: TravelState):

    datetime.strptime(
        state["date"],
        "%Y-%m-%d"
    )

    if state["days"] <= 0:
        raise ValueError("Days must be greater than 0")

    if state["budget"] <= 0:
        raise ValueError("Budget must be greater than 0")

    if state["people"] <= 0:
        raise ValueError("Persons must be greater than 0")

    return state

#____________________________________________
#Creating Country-City Node
def resolve_country_node(state: TravelState):

    origin_data = geocode_city(
        state["origin"]
    )

    dest_data = geocode_city(
        state["destination"]
    )

    state["origin_country"] = (
        origin_data["country_code"]
    )

    state["dest_country"] = (
        dest_data["country_code"]
    )

    state["dest_lat"] = (
        dest_data["latitude"]
    )

    state["dest_lon"] = (
        dest_data["longitude"]
    )

    print(
        f"Origin Country: {state['origin_country']}"
    )

    print(
        f"Destination Country: {state['dest_country']}"
    )

    return state
  
#____________________________________________
#Creating Currency Conversion Node
def resolve_currency_node(state: TravelState):
    
    state["home_currency"] = get_currency(state["origin_country"])
    state["dest_currency"] = get_currency(state["dest_country"])
    print(
    f"Home Currency: {state['home_currency']}"
    )

    print(
        f"Destination Currency: {state['dest_currency']}"
    )

    return state

#____________________________________________
#Creating Weather Node
def weather_node(state:TravelState):
    print("\nChecking Weather conditions for you...Hold on tight...\n")
    end_date = get_trip_end_date(state["date"], state["days"])
    
    weather = get_trip_weather(
        state["dest_lat"],
        state["dest_lon"],
        state["date"],
        end_date
    )

    state["weather_summary"] = weather

    return state

#____________________________________________
#Creating Hotel Node
def hotel_node(
    state: TravelState
):

    print(
        "\nChecking for best hotels...To make your stay memobrable...\n"
    )

    hotels = get_hotels(
        state["dest_lat"],
        state["dest_lon"]
    )

    state["hotel_options"] = hotels

    print(
        f"Hotels Found: {len(hotels)}"
    )

    return state

#____________________________________________
#Creating Hotel Node
def attraction_node(state):

    print(
        "\nFinding some great attractions..."
    )

    attractions = get_attractions(
        state["dest_lat"],
        state["dest_lon"]
    )

    state["attractions"] = attractions

    print(
        f"Found {len(attractions)} attractions"
    )

    return state

#____________________________________________
#creating itinerary  Node
def itinerary_node(state: TravelState):
    print("\nI am all set, let me use my knowledge and prepare a best paln for you....hang on tight....get parepared....\n")

    prompt = f"""
    You are an expert travel planner. Create a detailed, practical, day-by-day travel itinerary.

    ─── TRIP DETAILS ───────────────────────────────────
    Origin : {state['origin']}
    Destination : {state['destination']}
    Trip Start Date: {state['date']}
    Number of days/length of trip : {state['days']}
    Number of people traveling: {state['people']}
    Budget : {state['budget']} {state['home_currency']}

    ─── CURRENCY INFO ──────────────────────────────────
    Home currency     : {state['home_currency']}
    Destination currency: {state['dest_currency']}

    ─── WEATHER FORECAST ───────────────────────────────
    {state.get('weather_summary', 'Not available')}

    ─── HOTEL OPTIONS ──────────────────────────────────
    {state.get('hotel_options', 'Not available')}

    ─── INSTRUCTIONS ────────────────────────────────────
    1. Show ALL prices in BOTH currencies: e.g. "₹4,200 (≈ ¥7,000)" or "¥5,000 (≈ ₹3,000)"
    2. Build a logical day-by-day plan using the attractions.
    3. Use weather data to plan outdoor vs indoor activities smartly.
    4. If weather is bad, extra rainy, first personal recommend to change dates and then plan trip accordingly.
    5. Add practical tips: transport, local customs, what to pack given the weather.
    6. Take help from {state['attractions']} and include those as well along with pricing/entry fees if it is applicable.
    7. End with a total cost summary broken down as: flights + hotel + food + activities = total, shown in both curreinces.
    8. If both {state['home_currency']} and {state['dest_currency']} are same then skip the conversion and show only in one currency.

    """
    response = llm.invoke(prompt)

    state['itinerary'] = response.content

    return state


#____________________________________________
#building the graph
graph = StateGraph(TravelState)

graph.add_node("planner", planner_node)
graph.add_node("validate",validate_node)
graph.add_node("country", resolve_country_node)
graph.add_node("currency", resolve_currency_node)
graph.add_node("weather", weather_node)
graph.add_node("hotel", hotel_node)
graph.add_node("attractions",attraction_node)
graph.add_node("itinerary", itinerary_node)

graph.set_entry_point("planner")
graph.add_edge("planner","validate")
graph.add_edge("validate","country")
graph.add_edge("country","currency")
graph.add_edge("currency","weather")
graph.add_edge("weather","hotel")
graph.add_edge("hotel","attractions")
graph.add_edge("attractions","itinerary")
graph.add_edge("itinerary", END)

app = graph.compile()

if __name__ == "__main__":

    origin = input("Origin: ")
    destination = input("Destination: ")
    date = str(input("Date(Format:YYYY-MM-DD): "))
    days = int(input("Days: "))
    people = int(input("Number of People Traveling: "))
    budget = int(input("Budget: "))

    result = app.invoke(
        {
            "origin": origin,
            "destination": destination,
            "days": days,
            "date": date,
            "people": people,
            "budget": budget,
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

    print("\n===== FINAL ITINERARY =====\n")
    print(result["itinerary"])