import os

from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.context_processor
def inject_static_version():
    static_path = os.path.join(app.root_path, 'static', 'Css', 'style.css')
    try:
        version = int(os.path.getmtime(static_path))
    except OSError:
        version = 1
    return dict(static_version=version)

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/weather')
def get_weather():
    city = request.args.get('city')
    weather_data = get_current_weather(city)
    return render_template(
        'weather.html',
        title=weather_data["name"],
        status=weather_data["weather"][0]["description"].capitalize(),
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}",
    )


    

if __name__ == '__main__':
    serve(app, host='0.0.0.0', port=8001)

