# Get input from user
total_seconds = int(input("Enter a duration in seconds: "))

# Calculate each time unit
days = total_seconds // (24 * 60 * 60)  # 86400 seconds in a day
remaining_seconds = total_seconds % (24 * 60 * 60)

hours = remaining_seconds // (60 * 60)  # 3600 seconds in an hour
remaining_seconds %= (60 * 60)

minutes = remaining_seconds // 60  # 60 seconds in a minute
seconds = remaining_seconds % 60

# Display results on separate lines
print(f"Days: {days}")
print(f"Hours: {hours}")
print(f"Minutes: {minutes}")
print(f"Seconds: {seconds}")