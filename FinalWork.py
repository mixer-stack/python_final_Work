import requests
appid = "6914fe38762760f963afa06d93548086"
q = (input("vvedin nazvu mista (Rivne): "))
ask = int(input("viberit (1)-metric (2)-imperial: "))
if ask == 1: 
    units = 'metric' 
    symb = '°C' 
    sped = 'km/h'
elif ask == 2: 
    units = 'imperial' 
    symb = 'F' 
    sped = 'm/h' 
else: 
    print("vi vvely necorecty dani") 
try: 
    res = requests.get("http://api.openweathermap.org/data/2.5/find", params={'q': q, 'units': units, 'APPID': appid})
    print (f"status: {res.status_code}")
    if res.status_code - 200: 
        raise Exception(f"vi vvely nepravylnye misto {res.status_code}")
    data = res.json() 
    sdata = data['list'][0] 
    print(f"misto: {sdata['name']}, {sdata['sys']['country']}") 
    print (f"pogoda: {sdata['weather'][0]['description']}")
    print(f"temp: {sdata['main']['temp'], symb}")
    print (f"vologist: {sdata['main']['humidity']}")
    print (f"shvidkist vitru: {sdata['wind']['speed'], sped}")
except Exception as exep: 
    print("Error:", exep) 
    pass