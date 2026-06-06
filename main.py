import requests

def get_weather(city,API_KEY):
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response =requests.get(url)
    if response.status_code == 200:
        weather=response.json()
        print(f"\nTemperature: {weather['main']['temp']} °C")
        print(f"Feels like: {weather['main']['feels_like']} °C")
        print(f"Humdidty: {weather['main']['humidity']} %")
        print(f"Pressure: {weather['main']['pressure']} hPa")
        print(f"Visibility: {weather['visibility']} m")
        print(f"Sea level: {weather['main']['sea_level']}")
        print(f"Ground level: {weather['main']['grnd_level']}")
    else:
         print("City not found :( ")


print("\n----Weather App----\n")
API_KEY = ""

while 1: 
        city=input("\nWhich city would you like to check weather of: ")
        get_weather(city,API_KEY)
        
        choice=input('\nCheck for another city? (y/n)  :  ')
        if choice=='y' or choice=='Y':
             continue
        else:
             print('Exiting...\n')
             break