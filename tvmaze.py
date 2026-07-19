import json
import pprint
import requests

url = "https://api.tvmaze.com/search/shows"
params = {"q": "Girls"}

response = requests.get(url, params)

if response.status_code == 200:
    data = json.loads(response.text)

    # Check if we actually got any search results back
    if data:
        # Access the first show match from the list
        top_result = data[0]["show"]

        # Extract the fields from the nested dictionary
        name = top_result.get("name", "Unknown Title")
        premiered = top_result.get("premiered", "Unknown Date")
        summary = top_result.get("summary", "No summary available.")

        print(f"{name} premiered on {premiered}.")
        print(summary)
    else:
        print("No shows found matching that query.")
else:
    print(f"Error: {response.status_code}")
