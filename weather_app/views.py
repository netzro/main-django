from django.shortcuts import render

import requests
import json
import os

api_key = os.environ.get("WEATHER_API_KEY")

def index(request):
	if request.method == "POST":
		city = request.POST.get("city")
		source = requests.get(f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}")
	
		list_of_data = source.json()
		
		data = {
	    "country": list_of_data["location"]["country"],
	    "coordinates": f"{list_of_data['location']['lat']},{list_of_data['location']['lon']}",
	    "temp": list_of_data["current"]["temp_c"],  # or temp_f
	    "pressure": list_of_data["current"]["pressure_mb"],  # or pressure_in
	    "humidity": list_of_data["current"]["humidity"],
	    "main": list_of_data["current"]["condition"]["text"],
	    "description": list_of_data["current"]["condition"]["text"],  # same as main
	    "icon": list_of_data["current"]["condition"]["icon"]
		}
		print(data)
	else:
		data = {}
	
	#return render(request, "weather_app/index.html", data)
	return render(request, "weather_app/index.html", {"data": data})