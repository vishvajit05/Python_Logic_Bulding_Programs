# Convert a given number of days into years, weeks and days.

days=int(input("Enter No of Days:-"))

# convert to years
years=days//365
remaining_Days=days%365
print("no. of years",years)
print("remaning days in year",remaining_Days)

# convert to weeks
weeks=days//7
remaining_Days=days%7
print("no. of weeks",weeks)
print("remaning days in weeks",remaining_Days)