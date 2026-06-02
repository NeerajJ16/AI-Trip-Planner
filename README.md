# ✈️ AI Travel Planner using LangGraph + GPT-OSS

An AI-powered travel planning assistant built with **LangGraph**, **Ollama GPT-OSS 120B**, and multiple real-world APIs.

The planner takes a user's trip details and automatically:

* Validates trip information
* Resolves countries from cities
* Detects local currencies
* Fetches destination weather forecasts
* Discovers nearby attractions
* Generates a detailed day-by-day travel itinerary

---

## 🚀 Features

### 🌍 Geolocation Intelligence

* Converts origin and destination cities into geographic information.
* Resolves destination country automatically.
* Retrieves destination coordinates for downstream tools.

### 💱 Currency Awareness

* Detects home and destination currencies.
* Shows travel costs in local and destination currencies.

### 🌤️ Weather-Aware Planning

* Fetches weather forecasts for the exact travel period.
* Adjusts activities based on weather conditions.
* Suggests indoor or outdoor plans depending on forecasts.

### 🏛️ Attraction Discovery

* Finds nearby attractions using location-based search.
* Provides real-world places for itinerary generation.
* Reduces hallucinations by grounding recommendations in live data.

### 🤖 AI Itinerary Generation


* Day-by-day schedules
* Attraction recommendations
* Local travel tips
* Budget-conscious suggestions
* Packing recommendations
* Weather-aware planning

---

## 🏗️ Architecture

```text
User Input
    │
    ▼
Planner Node
    │
    ▼
Validation Node
    │
    ▼
Country Resolution Node
    │
    ▼
Currency Resolution Node
    │
    ▼
Weather Node
    │
    ▼
Attractions Node
    │
    ▼
Itinerary Generator
    │
    ▼
Final Travel Plan
```

---

## 📂 Project Structure

```text
Trip Planner/
│
├── main.py
│
├── tools/
│   ├── geospace.py
│   ├── currency.py
│   ├── weather.py
│   ├── attractions.py
│   └── hotels.py
│
├── utils/
│   ├── helper.py
│   └── dates.py
│
├── .env
│
└── README.md
```

---

## 🛠️ APIs Used

### Nominatim (OpenStreetMap)

Used for:

* City geocoding
* Country resolution
* Coordinate lookup

### Open-Meteo

Used for:

* Weather forecasts
* Temperature forecasts
* Rain probability

### OpenStreetMap / Overpass

Used for:

* Attraction discovery
* Nearby places of interest

---

## 🤖 Model

Running locally using:

* Ollama
* GPT-OSS 120B

Example:

```bash
ollama serve
```

```bash
ollama run gpt-oss:120b
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Trip-Planner
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
MODEL=gpt-oss:120b
```

---

## ▶️ Run

```bash
python main.py
```

Example:

```text
Origin: Mumbai
Destination: Tokyo
Date: 2026-06-10
Days: 5
Number of People Traveling: 2
Budget: 3000
```

---

## 🔮 Future Improvements

* Flight search integration
* Hotel recommendations
* Restaurant discovery
* Multi-agent planning
* Streamlit UI
* Memory for previous trips
* Cost estimation engine
* Tool-calling agents
* Travel document checker
* Visa requirement checker

---

## 🎯 Learning Goals

This project demonstrates:

* LangGraph workflows
* Tool integration
* State management
* API orchestration
* LLM-powered planning
* Multi-step AI pipelines
* Real-world AI application development

---

