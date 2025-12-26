import json
import time
from datetime import datetime, timezone

JSON_TIMESTAMP_YEAR = 2019
FILENAME = "route.json"


def get_christmas_eve_timestamp(year: int) -> int:
    now_utc = datetime.now(timezone.utc)
    target_date = now_utc.replace(year=year, month=12, day=24)
    return int(target_date.timestamp()) * 1000


def read_route_json() -> list:
    with open(FILENAME, "r") as file:
        dict = json.load(file)
        return dict["destinations"]


def get_santa_status(current_time, route) -> str:
    # Case 1: Santa hasn't started
    if current_time < route[0]["arrival"]:
        return "Santa is sleeping at the North Pole."

    for i in range(len(route)):
        stop = route[i]

        # Case 2: Santa is delivering present at a city
        if stop["arrival"] <= current_time <= stop["departure"]:
            return f"🎁 DELIVERING PRESENTS! Location: {stop['city']} ({stop['region']}) ({stop['location']['lat']}, {stop['location']['lng']})"

        # if statement needed to avoid overflow
        if i < len(route) - 1:
            next_stop = route[i + 1]
            # Case 3: Santa is travelling
            if stop["departure"] < current_time < next_stop["arrival"]:
                return f"🛷 FLYING! From {stop['city']} ({stop['region']}) -> to {next_stop['city']} ({next_stop['region']})\n"

    # Case 4: Santa has finished
    return "🎅 Santa has finished his run! Back at North Pole."


def main():
    route_data = read_route_json()

    try:
        # clear screen with ANSI codes:
        print("\033[H\033[J", end="")
        while True:
            current_time = get_christmas_eve_timestamp(JSON_TIMESTAMP_YEAR)

            status = get_santa_status(current_time, route_data)
            print(status)

            time.sleep(30)

            # clear screen with ANSI codes:
            print("\033[H\033[J", end="")

    except KeyboardInterrupt:
        print("Tracking stopped.")


if __name__ == "__main__":
    main()
