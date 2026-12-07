# Fasting Tracker

A Python-based fasting tracker that allows users to start a fast, check their progress, and end a fast early.

## About the Project

I created this project as part of Sophia Learning's Introduction to Python Programming course.

The goal was to create a simple program that helps users keep track of how long they have been fasting and how much time they have left until reaching their fasting goal.

I chose this project because I personally use a habit tracker, and I wanted to explore how Python could help me track periods of time.

## Features

- **Start a Fast:** Enter how long you want to fast, and the program automatically records the start time and calculates when the fast will end.
- **Check Fast Progress:** See how long you have been fasting and how much time is left.
- **End Fast Early:** Choose to end your fast early, continue fasting, or return to the main menu.
- **Input Validation:** Checks user input and prevents invalid fasting times or menu selections.
- **Save Fasting Data:** Saves fasting information so the program can read it again when needed.

## How It Works

The program has three main options:

1. Start a fast
2. Check fast progress
3. End fast early

When a user starts a fast, the program records the current time and calculates the end time based on the fasting goal.

The program saves three values:

- Start Time
- Fasting Goal
- End Time

This information is stored in `fasting_tracker_data_file.txt` using JSON.

When the program runs again, it reads the saved information to determine whether there is an active fast.

The program also prevents users from starting another fast while one is already in progress.

If the user chooses to end a fast early, the saved fasting information is cleared.

The program uses the America/Chicago time zone so all fasting times are based on the same time zone.

## How to Run

### Requirements

- Python 3

No additional Python packages are required.

### Instructions

1. Download or clone this repository.
2. Open the project folder in a terminal.
3. Run the following command:

   ```bash
   python main.py
   ```

4. Choose an option from the main menu.
5. Follow the instructions displayed in the terminal.

When starting a fast, enter the fasting goal using the `HH:MM` format.

Examples:

- `04:30` = 4 hours and 30 minutes
- `16:00` = 16 hours
- `120:00` = 120 hours

The program automatically creates `fasting_tracker_data_file.txt` when a fast is started.

After completing an action, the program closes. Run it again to check your fasting progress or perform another action.

## Project Files

| File | Description |
|------|-------------|
| `main.py` | Contains the main menu and fasting tracker functionality. |
| `helper_functions.py` | Contains functions for reading, saving, checking, and formatting fasting information. |
| `.gitignore` | Excludes temporary Python files and personal fasting data. |
| `README.md` | Contains information about the project and how to use it. |

## Technologies Used

- Python 3
- JSON for saving and reading data
- `datetime` for working with dates and times
- `zoneinfo` for consistent time zone handling
- `re` for validating user input

## What I Learned

This project helped me practice several Python concepts, including:

- Functions and reusable code
- Variables and dictionaries
- Conditional statements
- Loops
- User input validation
- File handling
- Working with dates and times
- Troubleshooting and testing

One of the biggest challenges I encountered was making sure the fasting information remained saved after closing the program.

I learned how to test smaller parts of my code separately, identify what was causing a problem, and find a solution without having to redesign the entire program.

## Project Background

This project was created for Sophia Learning's Introduction to Python Programming course.

It represents my work learning Python fundamentals and applying them to a problem I personally wanted to solve.
