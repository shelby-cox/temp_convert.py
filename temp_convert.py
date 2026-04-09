# Author: Shelby Cox
# GitHub username: shelby-cox
# Date: 04/09/2026
# Description: Prompts user to insert a Celcius temperature and converts that temperature to Fahrenheit


# Prompt user
print("Please enter a Celsius temperature.")

# Get input
celsius = float(input())

# Convert
fahrenheit = (9/5) * celsius + 32

# Output result
print("The equivalent Fahrenheit temperature is:")
print(fahrenheit)