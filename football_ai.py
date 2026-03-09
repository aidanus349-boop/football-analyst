from groq import Groq
import os

# 1. SETUP: Initialize the AI Brain

# Keep your key secret! 

API_KEY = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=API_KEY)



# 2. THE DATABASE: Live data would be fetched here, but we use this structure for speed.

match_database = [

    {"league": "Premier League", "home": "Man City", "away": "Crystal Palace", "home_odds": 1.25, "over_1_5": 1.15},

    {"league": "Premier League", "home": "Arsenal", "away": "Aston Villa", "home_odds": 1.45, "over_1_5": 1.20},

    {"league": "La Liga", "home": "Real Madrid", "away": "Osasuna", "home_odds": 1.30, "over_1_5": 1.18},

    {"league": "Bundesliga", "home": "Bayern Munich", "away": "Bochum", "home_odds": 1.15, "over_1_5": 1.10},

    {"league": "Eredivisie", "home": "PSV", "away": "Volendam", "home_odds": 1.18, "over_1_5": 1.12},

    {"league": "Championship", "home": "Leicester", "away": "QPR", "home_odds": 1.42, "over_1_5": 1.28},

    {"league": "Turkish Super Lig", "home": "Galatasaray", "away": "Pendikspor", "home_odds": 1.22, "over_1_5": 1.15},

    {"league": "Scottish Prem", "home": "Celtic", "away": "Ross County", "home_odds": 1.15, "over_1_5": 1.10}

]



# 3. THE PROMPT: Tactical instructions for the AI

prompt = f"""

You are an elite sports betting analyst. Here is today's data: {match_database}.

Your mission:

1. Filter matches for a 'Home Win' AND 'Over 1.5 Goals'.

2. Prioritize stability and high probability.

3. Output the Top 10 matches only.

4. Format: **[League]** Home vs Away (Win Odds: X | Over 1.5: Y).

5. Add a 1-sentence tactical note on the overall quality of the picks.

"""



# 4. EXECUTION: The call to the LLM

print("Scanning targets via Groq engine...")

chat_completion = client.chat.completions.create(

    messages=[{"role": "user", "content": prompt}],

    model="llama3-8b-8192", 

)



# 5. RESULT: Display

print("\n--- MASTER LIST SECURED ---\n")

print(chat_completion.choices[0].message.content)