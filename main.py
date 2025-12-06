import requests

print("Welcome to the Advice Generator!")

response = requests.get("https://api.adviceslip.com/advice")
data = response.json()

advice = data["slip"]["advice"]

print("\nHere is your advice for today:")
print(advice)
