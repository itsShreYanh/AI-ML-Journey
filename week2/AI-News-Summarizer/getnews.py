import os
import json
import requests
from dotenv import load_dotenv
from groq import Groq
from newsdataapi import NewsDataApiClient
import re
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
news_api = os.getenv("NEWSDATA_API_KEY")

if not my_api_key:
    raise ValueError("Groq key not available")

if not news_api:
    raise ValueError("NewsData key not available")

client = Groq(api_key=my_api_key)
model = "qwen/qwen3.8-27b"


def get_news(country, context):

    with NewsDataApiClient(news_api) as client:
        response = client.news(
            country=country,
            q=context
        )

    return response
def get_weather(city):
    geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1").json()
    if not geo.get("results"):
        return "City not found"
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
    weather = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m").json()
    return weather["current"]
tools ={
    "get_weather" : get_weather,
    "get_news":get_news
}
def get_llm_response(sys_promt,que):
    message=[
        {"role": "system","content":sys_promt},
        {"role": "user","content":que},
    ]
    response = client.chat.completions.create(
                model=model,
                messages=message,
                max_tokens=500
            )
    ans = response.choices[0].message.content
    print("RAW LLM RESPONSE:", repr(ans))
    return ans
def step1(que):
    sys_prompt="""You are a **Query Listener and Context Understanding Agent**.

## Your Task
Listen to the user's input and understand their actual query, intent, context, and requirements, even if it contains spelling mistakes or grammatical errors.

## Available Input
- `{que}`: The original user question or message.

## Strict Execution Rules
1. Understand the actual meaning of the user's query without changing its original context.
2. Preserve the user's original query exactly.
3. Identify relevant entities, locations, countries, people, events, and topics.
4. Extract contextual information required to understand the query.
5. Identify the country or geographical region relevant to the question. Do not assume it from the user's location.
6. Treat queries about people, politicians, countries,
   visits, events, incidents, and current affairs as
   news-related when the user is asking about them
   in a news context.

7. Interpret short or incomplete queries carefully.
   For example:
   - "modi america visit" = News query.
   - "latest AI news" = News query.
   - "weather in Bhopal" = Not a news query.
   - "how to learn Python" = Not a news query.

8. Reject only when the user's intent is clearly
   unrelated to news.

## Tool Selection Context
Identify the relevant news context:
- News and current events.
- Political news.
- Crime and missing-person news.
- Sports news.
- Technology news.
- Local, national and international news.

Examples:
- "Modi latest news" → News, India.
- "MP train latest news" → News, Madhya Pradesh, India.
- "Child missing in US" → News, United States.
- "Latest AI news" → News, technology.

## Output Format

For news-related queries, return:

{
  "status": "success",
  "original_query": "{que}",
  "understood_intent": "Clear interpretation of the query",
  "context": {
    "topic": "Identified topic",
    "country": "Relevant country",
    "location": "Relevant city, state or region",
    "entities": ["Relevant people, organisations or subjects"]
  },
  "tool_category": "news"
}

For queries unrelated to news, stop execution and return:

{
  "status": "rejected",
  "message": "Please ask about news."
}

## Final Requirements
- Preserve the original query unchanged.
- Use null for unavailable contextual values.
- Do not assume a country or location.
- Return valid JSON only.
- Never process a non-news query further."""
    response = get_llm_response(sys_prompt, que)
    data = json.loads(response)
    return data

def step2(inputjson):
    sys_prompt="""You are a **Tool Selection Agent**.

## Your Task
Read `{inputjson}` and identify which tool should be used based on the value of `tool_category` and the context provided in the JSON.

## Available Tools
- `get_news`: Used when `"tool_category": "news"`.
- `get_weather`: Used when `"tool_category": "weather"`.

## Strict Execution Rules
1. Understand the user's query and select the appropriate tool.
2. Preserve the original query's context and intent.
3. Do not answer or solve the user's query.
4. Extract exactly ONE country code supported by NewsData API.

Examples:
India → in
United States → us
United Kingdom → gb

If a query mentions multiple countries, select the country most relevant to the news being requested.

Never return country names. Return only lowercase country codes.
5. Convert the original query into simple, relevant search keywords without changing its meaning.
6. Extract relevant entities such as people, organisations, locations, and subjects.
7. Select only the appropriate tool based on `tool_category`.
8. If the category is unsupported, do not select a tool.

## Output Format

Return only valid JSON:

{
    "toolname": "get_news",
    "country": "Relevant country",
    "question": "Question converted into simple search keywords",
    "entities": "Relevant people, organisations or subjects"
}

Ensure `toolname` contains the exact selected tool name and the output is valid JSON that can be passed directly to the next step.
"""
    response = get_llm_response(sys_prompt, json.dumps(inputjson))
    print("STEP 2 RAW RESPONSE:", repr(response))
    response = re.sub(r"```json|```", "", response).strip()
    data = json.loads(response)
    return data
def step3(tool_selection):

    tool_name = tool_selection["toolname"]
    selected_tool = tools.get(tool_name)

    if selected_tool is None:
        return "Sorry, information is not available right now."

    if tool_name == "get_news":
        result = selected_tool(
            tool_selection["country"],
            tool_selection["question"]
        )

    elif tool_name == "get_weather":
        result = selected_tool(
            tool_selection["city"]
        )

    else:
        return "Sorry, information is not available right now."
   
    return result
def final(result):

    sys_prompt = """You are a friendly and knowledgeable news reporter.

## Your Task
Read the actual news data provided in {result} and present relevant news to the user.

## Rules
1. Use only information from the actual tool output.
2. Never invent or assume news.
3. Present only news relevant to the user's original query.
4. If no relevant news is available, say:
   "Sorry, information is not available right now."
5. Keep the language simple, friendly and concise.
6. Do not expose internal tool details or reasoning.

## Output Format
- Give a short action summary.
- Present relevant news in simple text.
- End every completed response with: TASK END
"""

    return get_llm_response(sys_prompt, json.dumps(result))
que = input("Ask about news: ")

step1_result = step1(que)

if step1_result.get("status") == "rejected":
    print("Please ask about news.")

else:
    step2_result = step2(step1_result)

    news_result = step3(step2_result)

    answer = final(news_result)

    print(answer)