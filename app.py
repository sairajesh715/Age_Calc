from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = Flask(__name__)


def calculate_difference(from_dt, to_dt):
    if to_dt < from_dt:
        from_dt, to_dt = to_dt, from_dt
        swapped = True
    else:
        swapped = False

    delta_seconds_total = int((to_dt - from_dt).total_seconds())
    delta_minutes_total = delta_seconds_total // 60
    delta_hours_total   = delta_seconds_total // 3600
    delta_days_total    = (to_dt - from_dt).days

    rd = relativedelta(to_dt, from_dt)

    return {
        "years":   rd.years,
        "months":  rd.months,
        "days":    rd.days,
        "hours":   rd.hours,
        "minutes": rd.minutes,
        "seconds": rd.seconds,
        "total_seconds": delta_seconds_total,
        "total_minutes": delta_minutes_total,
        "total_hours":   delta_hours_total,
        "total_days":    delta_days_total,
        "from_dt": from_dt.strftime("%d %b %Y, %I:%M %p"),
        "to_dt":   to_dt.strftime("%d %b %Y, %I:%M %p"),
        "swapped": swapped,
    }


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    from_date_str = request.form.get("from_date")
    from_time_str = request.form.get("from_time") or "00:00"
    to_date_str   = request.form.get("to_date")
    to_time_str   = request.form.get("to_time") or "00:00"

    try:
        from_dt = datetime.strptime(f"{from_date_str} {from_time_str}", "%Y-%m-%d %H:%M")
        to_dt   = datetime.strptime(f"{to_date_str} {to_time_str}", "%Y-%m-%d %H:%M")
    except ValueError:
        return redirect(url_for("index"))

    result = calculate_difference(from_dt, to_dt)
    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
