import tkinter as tk, requests

def get_weather():
    lat, lon, key = e1.get(), e2.get(), e3.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={key}&units=metric"
    r = requests.get(url).json()
    t, h = r['main']['temp'], r['main']['humidity']
    l4.config(text=f"Temp: {t}°C\nHumidity: {h}%")

root = tk.Tk(); root.title("Weather App")
tk.Label(root, text="Lat").grid(row=0, column=0); e1 = tk.Entry(root); e1.grid(row=0, column=1)
tk.Label(root, text="Lon").grid(row=1, column=0); e2 = tk.Entry(root); e2.grid(row=1, column=1)
tk.Label(root, text="API Key").grid(row=2, column=0); e3 = tk.Entry(root, show="*"); e3.grid(row=2, column=1)
tk.Button(root, text="Get Weather", command=get_weather).grid(row=3, columnspan=2)
l4 = tk.Label(root, text=""); l4.grid(row=4, columnspan=2)
root.mainloop()

#use api key: 77475c9aa01538f7e82e0c6fa468c65f
#lat:37.7749
#lon:122.4194