import requests

Api_key = "..."


print("🌦️  Welcome to the Weather Console!")
print("Type 'exit' to exit.\n")

while True:
        
    city = input("What city you want? Use city and country: ")

    if city.lower() == "exit":
        print("Bye...... For NOW.......")
        break


    response = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Api_key}&units=metric"
    )

    if response.status_code == 200:
        data = response.json()
        cityy = data["name"]
        wind = data["wind"]["speed"]
        temp = data["main"]["temp"]
        temp_max = data["main"]["temp_max"]
        temp_min = data["main"]["temp_min"]
        temp_feel = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]


        print("\n===== WEATHER REPORT =====")
        print(f"City: {cityy}")
        print(f"Condition: {description.capitalize()}")
        print(f"Temperature: {temp}°C")
        print(f"Feels like: {temp_feel}°C")
        print(f"Max temperature: {temp_max}°C")
        print(f"Min temperature: {temp_min}°C")
        print(f"Humidity: {humidity}%")
        print(f"Wind speed: {wind} m/s")
        print("==========================\n")

    else:
        print("❌ Something went wrong! Check the city name or your API key or i will LEAK your browser History.")

