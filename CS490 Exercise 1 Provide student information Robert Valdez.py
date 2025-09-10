import requests
import json

url = 'https://student-info-api.netlify.app/.netlify/functions/submit_student_info'

studentInfo = {
    "UCID": "rmv6",
    "first_name": "Robert",
    "last_name": "Valdez",
    "github_username": "rv022",
    "discord_username": "romarezi",
    "favorite_cartoon": "Pokemon",
    "favorite_language": "C",
    "movie_or_game_or_book": "Ghost of Tsushima",
    "section": "103"
}

headers = {'Content-type': 'application/json; charset=UTF-8'}

response = requests.post(url, data=json.dumps(studentInfo), headers=headers)

if response.status_code == 201:  
    data = response.json()
    print("POST Request Successful:")
    print(data)
else:
    print(f"Error: {response.status_code}")