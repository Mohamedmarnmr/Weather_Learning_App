import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    city = location_entry.get().strip()
    if not city:
        messagebox.showwarning("تنبيه", "من فضلك أدخل اسم المدينة أولاً!")
        return

    try:
        # جلب بيانات الطقس من wttr.in
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()

        # استخراج البيانات الحالية
        current = data['current_condition'][0]
        temperature = f"{current['temp_C']}°C"
        humidity = f"{current['humidity']}%"
        wind_speed = f"{current['windspeedKmph']} km/h"
        pressure = f"{current['pressure']} hPa"
        precipitation = f"{current['precipMM']} mm"

        # تحديث القيم
        temp_label.config(text=f"Temperature: {temperature}")
        humidity_label.config(text=f"Humidity: {humidity}")
        wind_label.config(text=f"Wind Speed: {wind_speed}")
        pressure_label.config(text=f"Pressure: {pressure}")
        precipitation_label.config(text=f"Precipitation: {precipitation}")

    except Exception as e:
        messagebox.showerror("Error", f"حدث خطأ أثناء جلب البيانات:\n{e}")

# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("Weather Forecast")
root.geometry("550x450")
root.resizable(False, False)
root.configure(bg="white")

# عنوان الموقع
location_frame = tk.Frame(root, bg="white")
location_frame.pack(pady=20)

location_label = tk.Label(location_frame, text="Location:", font=("Arial", 16, "bold"), bg="white")
location_label.grid(row=0, column=0, padx=10)

location_entry = tk.Entry(location_frame, font=("Arial", 14), width=20)
location_entry.grid(row=0, column=1, padx=10)

search_button = tk.Button(location_frame, text="Search", font=("Arial", 10, "bold"), command=get_weather)
search_button.grid(row=0, column=2, padx=10)

# فاصل
tk.Label(root, text="", bg="white").pack(pady=10)

# معلومات الطقس
temp_label = tk.Label(root, text="Temperature: --", font=("Arial", 14), bg="white", anchor="w", justify="left")
temp_label.pack(anchor="w", padx=100, pady=10)

humidity_label = tk.Label(root, text="Humidity: --", font=("Arial", 14), bg="white", anchor="w", justify="left")
humidity_label.pack(anchor="w", padx=100, pady=10)

wind_label = tk.Label(root, text="Wind Speed: --", font=("Arial", 14), bg="white", anchor="w", justify="left")
wind_label.pack(anchor="w", padx=100, pady=10)

pressure_label = tk.Label(root, text="Pressure: --", font=("Arial", 14), bg="white", anchor="w", justify="left")
pressure_label.pack(anchor="w", padx=100, pady=10)

precipitation_label = tk.Label(root, text="Precipitation: --", font=("Arial", 14), bg="white", anchor="w", justify="left")
precipitation_label.pack(anchor="w", padx=100, pady=10)

root.mainloop()
