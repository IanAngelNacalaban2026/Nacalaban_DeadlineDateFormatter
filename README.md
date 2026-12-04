# Deadline and Date Formatter

**Author:** Ian Angel Nacalaban  
**Section:** Dahlia  
**Repository:** `Nacalaban_DeadlineDateFormatter`  

A simple Python program created for **Activity 2: Deadline and Date Formatter**. This tool collects an event title and numeric date inputs, then displays the deadline in a clean, human-readable format using Python's built-in `datetime` library.

---

## Project Overview

Numeric dates (like `2026`, `6`, `3`) can be hard to read at a glance and lack context like the day of the week. This program converts raw numbers into a structured calendar format so classmates can easily read event deadlines.

### Required Inputs
* Event Title
* Year
* Month
* Day

---

## Version History & Commit Differences

This repository tracks the development of the program across two main versions:

### Commit 1: `Initial version - basic input and output`
* **Functionality:** Prompts the user for the event title, year, month, and day, then prints the raw text and numbers directly to the console.
* **Limitations:** 
  * No date/time formatting is applied (displays the month as a number instead of its name).
  * Event title is not standardized in uppercase.
  * Missing required output fields (`Date` in full readable format and `Weekday`).

### Commit 2: `Added date formatting`
* **Functionality:** Upgrades the script using Python's `datetime` module (`from datetime import date`) and string formatting methods.
* **Key Improvements:**
  * **Date Object Creation (`date(year, month, day)`):** Converts integer inputs into a valid calendar date object.
  * **Readable Date & Month Name (`.strftime("%B")`):** Converts numeric months into full month names (e.g., `6` → `June`) and builds a clean `Month Day, Year` string.
  * **Automatic Weekday Detection (`.strftime("%A")`):** Determines and displays the exact day of the week for the given date (e.g., `Wednesday`).
  * **Title Standardization (`.strip()` & `.upper()`):** Cleans extra spaces and formats the event title in all caps.

---

## Sample Run (Version 2)

**Input:**
```text
Enter event title: cs2 project submission
Enter year: 2026
Enter month: 6
Enter day: 3
```

**Output:**
```text
Formatted Output:
Event: CS2 PROJECT SUBMISSION
Date: June 3, 2026
Year: 2026
Month: June
Day: 3
Weekday: Wednesday
```
