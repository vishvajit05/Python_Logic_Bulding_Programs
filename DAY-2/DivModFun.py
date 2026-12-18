# Convert seconds into hours, minutes and seconds using divmod(). 

total_seconds=int(input("Enter total Seconds:-"))

hours , remening_seconds=divmod(total_seconds,3600)
minutes, seconds=divmod(remening_seconds,60)

print("NO. of Hours:-",hours)
print("NO. sof minutes:-",minutes)
print("NO. of seconds:-",seconds)
