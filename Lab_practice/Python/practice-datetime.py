import datetime

# Q1. Current date and time
current = datetime.datetime.now()
print("Current Date and Time:", current)

# Q2. Current date
today = datetime.date.today()
print("Today's Date:", today)

print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

# Q3. Accept examination date
exam_date = input("Enter Exam Date (YYYY-MM-DD): ")

# Convert string into date
exam_date = datetime.datetime.strptime(
    exam_date, "%Y-%m-%d"
).date()

# Q4. Display examination date
print("Examination Date:", exam_date)

# Q5. Calculate remaining days
remaining = exam_date - today

print("Days Remaining:", remaining.days)