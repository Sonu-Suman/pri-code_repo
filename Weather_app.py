import tkinter as tk
import requests


# API - e9bc647994602672a7ea5fb3d9137b48
# APi url :-  api.openweathermap.org/data/2.5/forecast?q={city name},{state code},{country code}&appid={API key}


def format_response(weather):
    try:
        name = weather['name']
        description = weather['weather'][0]['description']
        temp = weather['main']['temp']
        # temp_min = weather['main']['temp_min']
        temp_max = weather['main']['temp_max']
        hum = weather['main']['humidity']
        wind = weather['wind']['speed']

        final_str = 'City : ' + name + ' \n' + 'Condition : ' + description + ' \n' + 'Temperature : ' + str(
            temp) + '°F' + '\n' + 'Maximum Temperature : ' + str(temp_max) + '°F' + '\n' + 'Humidity : ' + str(
            hum) + '%' + '\n' + 'Wind Speed : ' + str(wind) + 'km/h.'
    except:
        final_str = "Please check your city because there was a problem retrieving \nweather data."

    return final_str


def test_function(city):
    weather_key = 'e9bc647994602672a7ea5fb3d9137b48'
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'APPID': weather_key, 'q': city, 'units': 'imperial'}
    response = requests.get(url, params=params)
    weather = response.json()
    # print(weather)

    label1['text'] = format_response(weather)
    # print(weather['weather'][0]['icon'])


root = tk.Tk()
WIDTH = 800
HEIGHT = 600
root.title('Weather App')

canvas = tk.Canvas(root, height=HEIGHT, width=WIDTH)
canvas.pack()

background_image = tk.PhotoImage(file='C:/Users/HP/vscode/project/pri-code_repo/planet.png')
background_label = tk.Label(root, image=background_image)
background_label.place(relx=0, rely=0, relwidth=1, relheight=1)

frame = tk.Frame(root, bg='#80c1ff', bd=5)
frame.place(relx=0.5, rely=0.1, relwidth=0.75, relheight=0.1, anchor='n')

entry_bar = tk.Entry(frame, bg='#c0c0c0', font=('arial', 20, 'bold'))
entry_bar.place(relwidth=0.65, relheight=1)

button2 = tk.Button(frame, text='Get Weather', bg='gray', fg='blue', command=lambda: test_function(entry_bar.get()))
button2.config(font=('arial', 12, 'bold'))
button2.place(relx=0.7, relwidth=0.3, relheight=1)

lower_frame = tk.Frame(root, bg='#80c1ff', bd=10)
lower_frame.place(relx=0.5, rely=0.25, relwidth=0.75, relheight=0.6, anchor='n')

label1 = tk.Label(lower_frame, font=('System', 17, 'bold'), anchor='nw', justify='left', bd=4)
label1.place(relwidth=1, relheight=1)

root.mainloop()
