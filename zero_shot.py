from google import genai
from google.genai import types
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {e}"
    
category=input("enter a category eg: animal, fodd, city...............................................................................................................")
item=input(f"enter a specific {category} to classify")

print("--------zero Shot learning--------")
zero_shot=f"Is {item} a {category} ? Answer yes or no "

print(f"prompt: {zero_shot}")
print(f"response: {generate_response(zero_shot)}")

print("-------------------------------------One short learning----------------------------------")
one_shot= f"""determine if this item belongs to the category,
example1:
category: fruit, 
item:apple, 
answer:yes, 
apple is a fruit, 
now try: 
category: {category}, 
item :{item},
answer"""

print(f"response: {generate_response(one_shot)}")

print("-------------------------------------Few short learning----------------------------------")
few_shot= f"""determine if this item belongs to the category,
example1:
category: fruit, 
item:apple, 
answer:yes, apple is a fruit
example2:
category: fruit, 
item:carrot, 
answer:no, carrot is not a fruit, carrot is a vegetable
example3:
category: vehicle, 
item:bicycle, 
answer:yes, bicycle is a vehicle
now try: 
category: {category}, 
item :{item},
 answer"""

print(f"response: {generate_response(few_shot)}")
