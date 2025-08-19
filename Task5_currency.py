import requests
print("Currency converter")

url="https://api.exchangerate-api.com/v4/latest/USD"
res=requests.get(url)
data=res.json()
rates=data['rates']

amt=float(input("Enter currency in USD:"))
target=input("Enter target currency(e.g. INR,EUR):").upper()

if target in rates:
    rate=rates[target]
    convert=round(amt*rate,2)
    print(f"{amt} USD={convert}{target}")
else:
    print("Try again")
