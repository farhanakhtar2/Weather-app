from tkinter import *
import requests
import time

# --- Function to fetch weather ---
def get_weather():
    city = city_entry.get()
    if city:
        try:
            url = f"http://api.weatherapi.com/v1/current.json?key=f2908c6168314ad280b185700251111&q={city}&aqi=yes"
            response = requests.get(url)
            data = response.json()

            if "error" in data:
                result_label.config(text=f"❌ {data['error']['message']}", fg="red")
            else:
                location = data["location"]["name"]
                country = data["location"]["country"]
                temp_c = data["current"]["temp_c"]
                condition = data["current"]["condition"]["text"]
                humidity = data["current"]["humidity"]
                wind = data["current"]["wind_kph"]

                result_label.config(
                    text=(
                        f"📍 {location}, {country}\n\n"
                        f"🌡 Temperature: {temp_c} °C\n"
                        f"🌤 Condition: {condition}\n"
                        f"💧 Humidity: {humidity}%\n"
                        f"🌬 Wind: {wind} km/h"
                    ),
                    fg="white"
                )
        except Exception as e:
            result_label.config(text=f"⚠️ Error: {e}", fg="red")
    else:
        result_label.config(text="⚠️ Please enter a city name!", fg="yellow")


# --- Function for animated gradient ---
def animate_gradient():
    global color_index
    colors = [
        ("#4e54c8", "#8f94fb"),  # purple-blue
        ("#2193b0", "#6dd5ed"),  # blue-cyan
        ("#cc2b5e", "#753a88"),  # pink-purple
        ("#4568dc", "#b06ab3"),  # indigo-violet
        ("#f7971e", "#ffd200"),  # sunrise yellow
    ]

    start, end = colors[color_index % len(colors)]
    next_start, next_end = colors[(color_index + 1) % len(colors)]

    for i in range(0, 100):
        r1 = int(int(start[1:3], 16) + (int(next_start[1:3], 16) - int(start[1:3], 16)) * i / 100)
        g1 = int(int(start[3:5], 16) + (int(next_start[3:5], 16) - int(start[3:5], 16)) * i / 100)
        b1 = int(int(start[5:7], 16) + (int(next_start[5:7], 16) - int(start[5:7], 16)) * i / 100)

        r2 = int(int(end[1:3], 16) + (int(next_end[1:3], 16) - int(end[1:3], 16)) * i / 100)
        g2 = int(int(end[3:5], 16) + (int(next_end[3:5], 16) - int(end[3:5], 16)) * i / 100)
        b2 = int(int(end[5:7], 16) + (int(next_end[5:7], 16) - int(end[5:7], 16)) * i / 100)

        color1 = f'#{r1:02x}{g1:02x}{b1:02x}'
        color2 = f'#{r2:02x}{g2:02x}{b2:02x}'
        create_gradient(color1, color2)
        win.update()
        time.sleep(0.05)

    color_index += 1
    win.after(100, animate_gradient)


# --- Helper to draw gradient on canvas ---
def create_gradient(color1, color2):
    canvas.delete("gradient")
    for i in range(0, 650):
        r = int(int(color1[1:3], 16) + (int(color2[1:3], 16) - int(color1[1:3], 16)) * i / 650)
        g = int(int(color1[3:5], 16) + (int(color2[3:5], 16) - int(color1[3:5], 16)) * i / 650)
        b = int(int(color1[5:7], 16) + (int(color2[5:7], 16) - int(color1[5:7], 16)) * i / 650)
        color = f'#{r:02x}{g:02x}{b:02x}'
        canvas.create_line(0, i, 550, i, fill=color, tags=("gradient"))


# --- Main window setup ---
win = Tk()
win.title("🌈 Animated Weather App")
win.geometry("550x650")
win.resizable(False, False)

canvas = Canvas(win, width=550, height=650, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# --- Widgets ---
title = Label(win, text="☀️ Weather App ☁️", font=("Helvetica", 26, "bold"),
              bg="#4e54c8", fg="white")
title.place(x=120, y=40)

city_entry = Entry(win, font=("Arial", 18), justify="center", bd=2, relief=SOLID)
city_entry.place(x=100, y=140, width=350, height=40)
city_entry.insert(0, "Enter city name")

check_btn = Button(win, text="Check Weather 🌦",
                   font=("Arial", 14, "bold"),
                   bg="#FFD700", fg="black",
                   relief=FLAT, command=get_weather)
check_btn.place(x=200, y=200, width=150, height=40)

result_label = Label(win, text="", font=("Arial", 15, "bold"),
                     bg="#4e54c8", fg="white", justify="center", wraplength=400)
result_label.place(x=80, y=280, width=400, height=250)

footer = Label(win, text="© 2025 Farhan Weather App", font=("Arial", 10),
               bg="#4e54c8", fg="white")
footer.place(x=180, y=600)

# --- Start gradient animation ---
color_index = 0
animate_gradient()

win.mainloop()
