from flask import Flask, render_template
import os

app = Flask(__name__)

# Define routes for each analysis dashboard
@app.route('/')
def index():
    return render_template("index.html")

@app.route('/dashboard/on_time_delivery')
def on_time_delivery():
    return render_template("on_time_delivery.html",
                           kpi=open("static/kpi_on_time_rate.txt").read(),
                           avg_time=open("static/kpi_avg_delivery_time.txt").read())

@app.route('/dashboard/flight_delay')
def flight_delay():
    return render_template("flight_delay.html",
                           acc=open("static/kpi_flight_delay_accuracy.txt").read())

@app.route('/dashboard/vehicle_maintenance')
def vehicle_maintenance():
    return render_template("vehicle_maintenance.html",
                           rate=open("static/kpi_maintenance_rate.txt").read(),
                           urgent=open("static/kpi_urgent_maintenance_count.txt").read())

@app.route('/dashboard/last_mile_delivery')
def last_mile():
    return render_template("last_mile_delivery.html")

@app.route('/dashboard/public_transport')
def public_transport():
    return render_template("public_transport.html")

@app.route('/dashboard/traffic_congestion')
def traffic_congestion():
    return render_template("traffic_congestion.html",
                           avg=open("static/kpi_avg_traffic_weight.txt").read(),
                           peak=open("static/kpi_peak_hour.txt").read())

if __name__ == "__main__":
    app.run(debug=True)
