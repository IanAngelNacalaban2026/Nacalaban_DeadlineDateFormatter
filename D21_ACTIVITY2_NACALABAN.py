# Version 2: Deadline and Date Formatter using the datetime module
from datetime import date

# 1. Get inputs from the user
event_title = input("Enter event title: ").strip()
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

# 2. Create a date object and format the values
event_date = date(year, month, day)
formatted_title = event_title.upper()
readable_date = f"{event_date.strftime('%B')} {event_date.day}, {event_date.year}"
month_name = event_date.strftime("%B")
weekday_name = event_date.strftime("%A")

# 3. Display the formatted output
print("\nFormatted Output:")
print(f"Event: {formatted_title}")
print(f"Date: {readable_date}")
print(f"Year: {event_date.year}")
print(f"Month: {month_name}")
print(f"Day: {event_date.day}")
print(f"Weekday: {weekday_name}")