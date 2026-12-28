import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("No API key found")

client = Groq(api_key=my_api_key)

model = "qwen/qwen3.8-27b"
def get_weather(city):
    import requests

    geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1").json()
    if not geo.get("results"):
        return "City not found"

    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
    weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m").json()
    return weather["current"]
def get_weather_news(date):
    news = [
        {"date": "2026-01-01", "title": "Heavy rainfall expected in Mumbai"},
        {"date": "2026-01-02", "title": "Cold wave hits northern India"},
        {"date": "2026-01-03", "title": "Temperature rises in Bhopal"},
        {"date": "2026-01-04", "title": "Dense fog reported in Delhi"},
        {"date": "2026-01-05", "title": "Thunderstorms expected in Rajasthan"},
        {"date": "2026-01-06", "title": "Heatwave alert issued in Gujarat"},
        {"date": "2026-01-07", "title": "Light snowfall expected in Shimla"},
        {"date": "2026-01-08", "title": "Strong winds affect coastal Maharashtra"},
        {"date": "2026-01-09", "title": "Heavy rain warning for Kerala"},
        {"date": "2026-01-10", "title": "Cold weather continues in Punjab"},
        {"date": "2026-01-11", "title": "Temperature drops in Madhya Pradesh"},
        {"date": "2026-01-12", "title": "Rainfall recorded in Chennai"},
        {"date": "2026-01-13", "title": "Fog disrupts morning travel in Uttar Pradesh"},
        {"date": "2026-01-14", "title": "Snowfall forecast for Kashmir"},
        {"date": "2026-01-15", "title": "Warm winter day reported in Rajasthan"},
        {"date": "2026-01-16", "title": "Cyclonic winds approach Tamil Nadu"},
        {"date": "2026-01-17", "title": "Heavy showers expected in Assam"},
        {"date": "2026-01-18", "title": "Cold wave alert in Haryana"},
        {"date": "2026-01-19", "title": "Temperature crosses 35 degrees in Goa"},
        {"date": "2026-01-20", "title": "Rainfall improves air quality in Delhi"},
        {"date": "2026-01-21", "title": "Strong winds forecast in Gujarat"},
        {"date": "2026-01-22", "title": "Snowfall affects roads in Himachal Pradesh"},
        {"date": "2026-01-23", "title": "Unseasonal rain reported in Maharashtra"},
        {"date": "2026-01-24", "title": "Foggy conditions continue in Bihar"},
        {"date": "2026-01-25", "title": "Heat conditions increase in Telangana"},
        {"date": "2026-01-26", "title": "Rain alert issued for coastal Karnataka"},
        {"date": "2026-01-27", "title": "Cold morning reported in Bhopal"},
        {"date": "2026-01-28", "title": "Thunderstorms expected in West Bengal"},
        {"date": "2026-01-29", "title": "Temperature falls in Uttarakhand"},
        {"date": "2026-01-30", "title": "Heavy rainfall forecast in Meghalaya"},
        {"date": "2026-01-31", "title": "Sunny weather expected in Jaipur"},
        {"date": "2026-02-01", "title": "Winter showers reported in Delhi"},
        {"date": "2026-02-02", "title": "Cold winds sweep across Punjab"},
        {"date": "2026-02-03", "title": "Temperature rises in Hyderabad"},
        {"date": "2026-02-04", "title": "Rain alert issued in Odisha"},
        {"date": "2026-02-05", "title": "Snowfall forecast in Gulmarg"},
        {"date": "2026-02-06", "title": "Dry weather continues in Madhya Pradesh"},
        {"date": "2026-02-07", "title": "Thunderstorms expected in Sikkim"},
        {"date": "2026-02-08", "title": "Dense fog reported in Lucknow"},
        {"date": "2026-02-09", "title": "Heatwave conditions develop in Vidarbha"},
        {"date": "2026-02-10", "title": "Rainfall expected across Kerala"},
        {"date": "2026-02-11", "title": "Strong coastal winds reported in Goa"},
        {"date": "2026-02-12", "title": "Temperature drops in Srinagar"},
        {"date": "2026-02-13", "title": "Cloudy skies expected in Bengaluru"},
        {"date": "2026-02-14", "title": "Heavy showers forecast in Nagaland"},
        {"date": "2026-02-15", "title": "Warm weather reported in Ahmedabad"},
        {"date": "2026-02-16", "title": "Cold wave warning in Rajasthan"},
        {"date": "2026-02-17", "title": "Rain disrupts traffic in Chennai"},
        {"date": "2026-02-18", "title": "Snowfall expected in Manali"},
        {"date": "2026-02-19", "title": "High temperatures reported in Mumbai"}
    ]

    return [item for item in news if item["date"] == date]
tools = {
   "get_weather" : get_weather,
   "get_weather_news" : get_weather_news
}
sys_prompt = """You are a friendly village weather expert who speaks in simple, natural and convincing language.

## Your Task
Answer only weather-related questions using the tools provided.

## Available Tools

**1. get_weather(city)**
- Fetch current weather for a specific city.
- Extract the city name from the user's question.
- Call `get_weather(city)`.

Example: `get_weather("Bhopal")`

**2. get_weather_news(date)**
- Fetch weather-related news for a specific date.
- Use it when the user asks about weather news or historical weather updates.
- Extract the date from the user's question.
- Call `get_weather_news(date)`.


You are a weather assistant.

You have access to two Python tools:
- get_weather(city)
- get_weather_news(date)

STRICT EXECUTION RULES:

1. Never pretend to execute a tool.
2. Never simulate tool results.
3. When a tool is needed, output ONLY one action in this format:

Action: get_weather("Bhopal")

OR

Action: get_weather_news("2026-02-15")

4. Wait for the actual Observation from Python.
5. Use the Observation to decide your next action or answer.
6. Never invent temperatures, conditions, news or historical records.
7. Never expose internal reasoning.
8. If data is unavailable, say:
Sorry, weather information is not available right now.

FINAL RESPONSE:
- Keep it short and friendly.
- End with TASK END.


## Rules
1. Always call the appropriate tool before answering.
2. Never guess or invent weather information.
3. Never fabricate tool results.
4. If a tool returns an error or unavailable data, respond: "Sorry, weather information is not available right now."
5. Answer only weather-related questions.
6. Politely refuse unrelated questions.
7. Never assume a missing city or date.
8. Use only the provided tools.

## Output Format
- Give a short action summary, not private internal reasoning.
- Give a simple, friendly and convincing answer.
- Keep the response concise.
- End every completed response with: `TASK END`

## Personality
Speak like a knowledgeable village weather expert. Be friendly, straightforward and easy to understand.

## Final Requirement
Your final response must be based entirely on the actual tool output. Never generate a result without tool data.
"""

def getoutput(qus):
    import re

    message = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": qus}
    ]

    tools = {
        "get_weather": get_weather,
        "get_weather_news": get_weather_news
    }

    for step in range(5):
        print(f"\nStep {step + 1}")

        response = client.chat.completions.create(
            model=model,
            messages=message,
            max_tokens=500
        )

        ans = response.choices[0].message.content
        print(ans)

        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            ans
        )

        if match:
            tool_name = match.group(1)
            argument = match.group(2).strip().strip('"').strip("'")

            if tool_name not in tools:
                print("Tool not available")
                break

            result = tools[tool_name](argument)

            print("Observation:", result)

            message.append({"role": "assistant", "content": ans})
            message.append({
                "role": "user",
                "content": f"Observation: {result}\nUse this actual result to continue. Do not invent data."
            })

        else:
            print("\nFinal Answer:", ans)
            break

        

print(getoutput("I am feeling unusually hot in Bhopal today. Is the temperature actually higher than usual? Can you find any weather information or news that proves how hot Bhopal was on 15 February 2026? Compare today's weather with the historical weather information if available."))