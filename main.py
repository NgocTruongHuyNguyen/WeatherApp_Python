import tkinter as tk
import requests
import customtkinter as ctk
from PIL import Image
from io import BytesIO

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("500x500")
app.title("Weather App")

API_KEY = "decec36242eb6b70825ff40bf30234f7"

searchFrame = ctk.CTkFrame(app)
searchFrame.pack(pady=10)

weatherFrame = ctk.CTkFrame(app, width=400, height=250)
weatherFrame.pack(pady=20)

iconLabel = ctk.CTkLabel(weatherFrame, text="")
iconLabel.pack()

# Input
cityEntry = ctk.CTkEntry(searchFrame, placeholder_text="Enter city", width=200)
cityEntry.pack(side="left", padx=10)

cityLabel = ctk.CTkLabel(weatherFrame, text="", font=("Arial", 22))
cityLabel.pack(pady=10)

tempLabel = ctk.CTkLabel(weatherFrame, text="", font=("Arial", 40))
tempLabel.pack()

descLabel = ctk.CTkLabel(weatherFrame, text="", font=("Arial", 16))
descLabel.pack()

extraLabel = ctk.CTkLabel(weatherFrame, text="", font=("Arial", 14))
extraLabel.pack(pady=10)

feelLikeLabel = ctk.CTkLabel(weatherFrame, text="", font=("Arial", 14))
feelLikeLabel.pack()

def getWeather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    # print(response)
    return response.json()

def search():
    city = cityEntry.get()
    #print (city)
    data = getWeather (city)
    #print(data)

    iconCode = data["weather"][0]["icon"]
    iconUrl = f"http://openweathermap.org/img/wn/{iconCode}@2x.png"

    img_data = requests.get(iconUrl).content
    img = Image.open(BytesIO(img_data))
    img = ctk.CTkImage(light_image=img, dark_image=img, size=(100, 100))

    iconLabel.configure(image=img)

    if data["cod"] != 200:
        print ("City not found")
        cityLabel.configure(text="City not found")
        tempLabel.configure(text="")
        descLabel.configure(text="")
        extraLabel.configure(text="")
        return
    else:
        print("City Found")
        temp = round(data["main"]["temp"])
        desc = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        feelLike = round(data["main"]["feels_like"])

        cityLabel.configure(text=city.title())
        tempLabel.configure(text=f"{temp}°C")
        descLabel.configure(text=desc.capitalize())
        extraLabel.configure(text=f"Humidity: {humidity}% | Wind: {wind} m/s")
        feelLikeLabel.configure(text=f"Feel Like: {feelLike}°C")
    print(data)

#Button
searchButton = ctk.CTkButton(searchFrame, text="Search", font=("Arial", 15), command=search)
searchButton.configure(width=100, height=35)
searchButton.pack(side="left")

resultLabel = tk.Label(app, text="", font=("Arial", 12))
resultLabel.pack(pady=20)

app.mainloop()

