# Allows the program to check if the user's fasting time
# follows the correct pattern we set
import re

# Allows the program to get the current date and time
# and use timedelta to add or subtract amounts of time
# for the calculations needed for the program
from datetime import datetime, timedelta

# Allows the program to use the Central time zone
# so all fasting times are based on the same time zone
from zoneinfo import ZoneInfo

# Imports the helper functions created in helper_functions.py
from helper_functions import (
    read_fasting_data_file,
    write_fasting_data_file,
    clear_past_fast_data,
    check_if_fast_is_active,
    convert_time_to_display_to_user,
)


# Displays the fasting information depending on what the user chooses
# Shows the start time, fasting goal, and end time
# If the user chooses Check Fast Progress or End Fast Early,
# it also displays Time Fasting and Time Left
def info_layout(fast_progress, fast_status, ended_early=False):
    print(
        "Fast started:",
        # Displays the day of the week, hours, minutes, seconds,
        # AM/PM, month, day, and year
        fast_progress["start_time"].strftime("%A %I:%M:%S %p %m/%d/%Y"),
    )

    print(
        "Fasting goal:",
        # Takes the calculated fasting goal and converts it
        # into an easy-to-read format for the user
        convert_time_to_display_to_user(fast_progress["fasting_goal"]),
    )
    # If the fast ended early, displays the actual time it ended.
    # If not, displays when the fast ends
    if ended_early:
        print(
            "Fast ended:",
            fast_progress["current_time"].strftime("%A %I:%M:%S %p %m/%d/%Y"),
        )

    else:
        print(
            "Fast ends:",
            fast_progress["end_time"].strftime("%A %I:%M:%S %p %m/%d/%Y"),
        )
    # Only displays Time Fasting and Time Left when checking progress
    # or when the user chooses to end or continue their fast
    if fast_status == "progress":
        print(
            "Time fasting:",
            convert_time_to_display_to_user(fast_progress["time_fasting"]),
        )

        print(
            "Time left:",
            convert_time_to_display_to_user(fast_progress["time_left"]),
        )


# Reusable function that displays an error message when the user enters an
# invalid option and asks them to try again
def incorrect_error_message(user_entry):
    # For clarity, it displays exactly what the user typed so they know
    # it is not a valid entry
    print(f'"{user_entry}" isn\'t a valid option. Please try again.')


# Gets the saved fasting information and calculates
# how long the user has been fasting and how much time is left
def calculate_fast_progress(fasting_data):
    # Converts the saved Start Time from text to time that Python can use
    start_time = datetime.fromisoformat(fasting_data["start_time"])

    # Separates the saved Fasting Goal into hours and minutes
    hours, minutes = fasting_data["fasting_goal"].split(":")

    # Converts the hours and minutes into an amount of time Python can use
    fasting_goal = timedelta(
        hours=int(hours),
        minutes=int(minutes),
    )

    # Converts the saved End Time from text back into a time Python can use
    end_time = datetime.fromisoformat(fasting_data["end_time"])

    # Gets the current time using the Central time zone
    current_time = datetime.now(ZoneInfo("America/Chicago"))

    # Calculates how long the user has been fasting
    time_fasting = current_time - start_time
    # Calculates how much time is left until the fasting goal is reached
    time_left = end_time - current_time

    # Returns all the fasting information together in a dictionary
    # so the other functions can use it without repeating these calculations
    return {
        "start_time": start_time,
        "fasting_goal": fasting_goal,
        "end_time": end_time,
        "current_time": current_time,
        "time_fasting": time_fasting,
        "time_left": time_left,
    }


# Allows the user to start a new fast and saves the fasting information
def start_a_fast():
    # Reads the saved information and checks if there is already an active fast
    fasting_data = read_fasting_data_file()
    fast_status = check_if_fast_is_active(fasting_data)

    # Prevents the user from starting another fast if one is already in progress
    if fast_status == "active":
        print()
        print("ERROR! Cannot start a fast because there is one in progress.")
        # Returns False because no new fast was started so the Main Menu
        # can continue running
        return False

    # Keeps asking the user for a fasting goal until a valid time is entered
    while True:
        print()

        # .strip() removes extra spaces before and after the user's input
        user_input = input(
            "How long would you like your fast to last?\n"
            "Enter the fasting time in HH:MM format, "
            "or enter Menu to return to the main menu: "
        ).strip()

        # Allows the user to return to the main menu
        if user_input.lower() == "menu":
            return False

        # Tries to check if the user's input is valid
        # and handles any errors so the program does not crash
        try:
            # Checks if the input follows the pattern we set
            # Hours must have at least two digits and minutes exactly two
            # HH:MM
            if not re.fullmatch(r"[0-9]{2,}:[0-9]{2}", user_input):
                # Stops the validation because the value is invalid
                # and lets Python handle the error without crashing
                raise ValueError

            # Separates the hours and minutes and converts them into numbers
            hours, minutes = user_input.split(":")

            hours = int(hours)
            minutes = int(minutes)

            # Makes sure the hours are not negative
            # and the minutes are between 0 and 59
            if hours < 0 or minutes < 0 or minutes > 59:
                raise ValueError

            # Prevents the user from starting a fast with a goal of zero
            if hours == 0 and minutes == 0:
                raise ValueError

            # Converts the hours and minutes into an amount of time
            fasting_goal = timedelta(
                hours=hours,
                minutes=minutes,
            )

            # Stops asking for input once the fasting goal is valid
            break

        # If the input is invalid, displays an error instead of crashing
        except (ValueError, OverflowError):
            incorrect_error_message(user_input)

    # Gets the current time and calculates when the fast will end
    start_time = datetime.now(ZoneInfo("America/Chicago"))
    end_time = start_time + fasting_goal

    # Converts the times into text so they can be saved in the .txt file
    fasting_data["start_time"] = start_time.isoformat()
    fasting_data["fasting_goal"] = user_input
    fasting_data["end_time"] = end_time.isoformat()

    # Saves the fasting information to the .txt file
    write_fasting_data_file(fasting_data)

    # Prepares the saved information so it can be displayed to the user
    fast_progress = calculate_fast_progress(fasting_data)

    print("YOUR FAST HAS STARTED!")
    print()

    # Displays the start time, fasting goal, and end time
    info_layout(fast_progress, "started")

    # Tells the Main Menu to close the program after saving
    return True


# Checks if there is an active fast and displays the user's fasting progress
def check_fast_progress():
    # Reads the saved data and checks if there is a fast in progress
    fasting_data = read_fasting_data_file()
    fast_status = check_if_fast_is_active(fasting_data)

    # If there is an active fast, calculates and displays the user's progress
    if fast_status == "active":
        # Calculates how long the user has been fasting and how much time is left
        fast_progress = calculate_fast_progress(fasting_data)

        print()
        print("YOUR FASTING PROGRESS")
        print()

        # Displays the fasting information, including Time Fasting and Time Left
        info_layout(fast_progress, "progress")

        # Tells the Main Menu to close the program after displaying the information
        return True

    else:
        print()
        print("ERROR! Cannot check fast progress because there is no fast in progress.")
        # Returns to the Main Menu because there is no active fast
        return False


# Allows the user to end an active fast early or choose to keep fasting
def end_fast_early():
    # Reads the saved data and checks if there is a fast in progress
    fasting_data = read_fasting_data_file()
    fast_status = check_if_fast_is_active(fasting_data)

    # If there is no active fast, displays an error and returns to the Main Menu
    if fast_status != "active":
        print()
        print("ERROR! Cannot end fast because there is no fast in progress.")
        return False

    # Keeps asking the user until a valid option is entered
    while True:
        print()

        user_input = input(
            "Are you sure you want to end your fast early?\n"
            "1. Yes, end my fast\n"
            "2. No, keep fasting\n"
            "3. Return to main menu\n"
            "Enter the number of your choice and press Enter to continue: "
        ).strip()

        # Returns to the Main Menu without changing the saved information
        if user_input == "3":
            return False

        # Stops asking once the user chooses Yes or No
        if user_input == "1" or user_input == "2":
            break

        # Displays an error if the user enters an invalid option
        incorrect_error_message(user_input)

    # Calculates how long the user has been fasting and how much time is left
    fast_progress = calculate_fast_progress(fasting_data)

    # If the user chooses Yes, clears the saved fasting information
    if user_input == "1":
        clear_past_fast_data(fasting_data)

        print()
        print("YOUR FAST HAS ENDED EARLY!")
        print()

        # Displays the fasting information using the actual end time
        info_layout(fast_progress, "progress", ended_early=True)

    # If the user chooses No, keeps the fast active and displays its progress
    else:
        print()
        print("YOUR FAST WILL CONTINUE!")
        print()

        info_layout(fast_progress, "progress")

    # Tells the Main Menu to close the program after completing the action
    return True


# Displays the Main Menu and allows the user to choose what they want to do
def main_menu():
    # Keeps the Main Menu running until an action is completed
    while True:
        print()
        print("FASTING TRACKER")
        print()
        print("1. Start a fast")
        print("2. Check fast progress")
        print("3. End fast early")
        print()

        # Asks the user to choose an option and removes extra spaces
        user_input = input(
            "Choose an option from above, enter the number, "
            "and press Enter to continue: "
        ).strip()

        # Calls Start a Fast when the user chooses option 1
        if user_input == "1":
            if start_a_fast() == True:
                return
            else:
                continue

        # Calls Check Fast Progress when the user chooses option 2
        elif user_input == "2":
            if check_fast_progress() == True:
                return
            else:
                continue

        # Calls End Fast Early when the user chooses option 3
        elif user_input == "3":
            if end_fast_early() == True:
                return
            else:
                continue

        # Displays an error if the user enters an invalid option
        else:
            incorrect_error_message(user_input)


# Starts the program by calling the Main Menu
main_menu()
