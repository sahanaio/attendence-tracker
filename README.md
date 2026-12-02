# Student Attendance & Grade Tracker

## Project Description
A lightweight command-line application built in Python that helps college students track subject-wise class attendance percentages, monitor 75% attendance eligibility thresholds, and log current course marks with local JSON persistence.

## Technologies Used
- **Language:** Python 3
- **Storage:** JSON (Standard `json` and `os` modules)
- **Version Control:** Git & GitHub

## Features
- **Subject Management:** Add or update attended classes, total classes held, and current marks percentage per subject.
- **Eligibility Alerts:** Automatically calculates attendance percentage and flags whether a subject meets the 75% attendance requirement.
- **Persistent Storage:** Saves all academic records locally in `records.json` across sessions.
- **Input Validation:** Prevents invalid class counts and empty subject entries.

## Execution Instructions
1. Clone the repository:
   ```bash
   git clone [https://github.com/sahanaio/attendance-grade-tracker.git](https://github.com/sahanaio/attendance-grade-tracker.git)
   cd attendance-grade-tracker