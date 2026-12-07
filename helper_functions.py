# Allows the program to save the fasting information in the text file
# and read it again when the user opens the program
import json

# Allows the program to get the current date and time
# so it can check when a fast started and when it should end
from datetime import datetime

# Allows the program to use the Central time zone
# so all fasting times are based on the same time zone
from zoneinfo import ZoneInfo

# Reads the fasting data file and returns the start time, fasting goal, and end time
def read_fasting_data_file():
    # Tries to read the file and returns the data inside
    try:
        with open("fasting_tracker_data_file.txt", "r") as fasting_data_file:
            fasting_data = json.load(fasting_data_file)
            return fasting_data

    # If the try above fails because the file is empty, missing, or damaged, returns
    # blank values so the program keeps running
    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "start_time": "",
            "fasting_goal": "",
            "end_time": "",
        }


# Creates the fasting data file if it doesn't exist yet, then saves the start time,
# fasting goal, and end time
def write_fasting_data_file(fasting_data):
    with open("fasting_tracker_data_file.txt", "w") as fasting_data_file:
        # Saves the fasting data in the file, spaced out so it's easy to read
        json.dump(fasting_data, fasting_data_file, indent=4)


# Clears the start time, fasting goal, and end time values
def clear_past_fast_data(fasting_data):
    fasting_data["start_time"] = ""
    fasting_data["fasting_goal"] = ""
    fasting_data["end_time"] = ""

    # Calls the write function to save the blank values in the file
    write_fasting_data_file(fasting_data)


# Checks the status of a fast and returns one of four answers:
# none (no fast on file), active (fast still in progress),
# completed (end time has passed), or invalid (end time can't be read)
def check_if_fast_is_active(fasting_data):
    # If the file has a blank end time, returns none
    if fasting_data["end_time"] == "":
        return "none"

    # Tries to get the current time and read the saved end time
    try:
        # Gets the current time in the Central time zone
        current_time = datetime.now(ZoneInfo("America/Chicago"))

        # Turns the saved end time from text back into a time Python can compare
        end_time = datetime.fromisoformat(fasting_data["end_time"])

    # If the try above fails because the saved end time can't be read, returns
    # invalid so the program keeps running
    except (ValueError, TypeError):
        return "invalid"

    # If the current time has not reached the end time, returns active
    if current_time < end_time:
        return "active"

    # If the end time has passed, returns completed
    return "completed"


# Takes an amount of time and returns it as an easy-to-read sentence
# such as "2 hours and 30 minutes"
def convert_time_to_display_to_user(fasting_time):
    total_minutes = int(fasting_time.total_seconds() // 60)

    # // divides and drops the remainder, so it gives the whole hours
    # % gives only the remainder, so it gives the minutes left over
    hours = total_minutes // 60
    minutes = total_minutes % 60

    # If there are no hours, returns only the minutes
    if hours == 0:
        if minutes == 1:
            return "1 minute"
        else:
            return f"{minutes} minutes"

    # If there are no minutes, returns only the hours
    if minutes == 0:
        if hours == 1:
            return "1 hour"
        else:
            return f"{hours} hours"

    # If there is 1 hour, uses "hour" instead of "hours"
    if hours == 1:
        hours_text = "1 hour"
    else:
        hours_text = f"{hours} hours"

    # If there is 1 minute, uses "minute" instead of "minutes"
    if minutes == 1:
        minutes_text = "1 minute"
    else:
        minutes_text = f"{minutes} minutes"

    # Returns the hours and minutes together in an easy-to-read sentence
    return f"{hours_text} and {minutes_text}"
