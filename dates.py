from datetime import datetime, timedelta

# Current date and time
now = datetime.now()
print("Current date and time:", now)

# Create specific date
specific_date = datetime(2025, 1, 1)
print("Specific date:", specific_date)

# Date formatting
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date:", formatted)

# Time difference
difference = specific_date - now
print("Days until 2025:", difference.days)

# Add 7 days
future_date = now + timedelta(days=7)
print("Date after 7 days:", future_date)