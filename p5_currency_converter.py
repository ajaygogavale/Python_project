import requests

# Function to fetch exchange rates
def get_exchange_rates(base_currency="USD"):
    API_KEY = "e20aa61249d3dc463d516d51"  # replace with your key
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if data["result"] != "success":
            print("Error fetching exchange rates:", data["error-type"])
            return None
        return data["conversion_rates"]
    
    except requests.RequestException as e:
        print("❌ Network error:", e)
        return None


# Currency Converter
def currency_converter():
    base = input("Enter the base currency (e.g., USD, INR, EUR): ").upper()
    target = input("Enter the target currency (e.g., USD, INR, EUR): ").upper()
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("❌ Invalid amount entered.")
        return
    
    rates = get_exchange_rates(base)
    if not rates:
        return
    
    if target not in rates:
        print("❌ Invalid target currency code.")
        return
    
    converted = amount * rates[target]
    print(f"\n✅ {amount} {base} = {converted:.2f} {target}")


# Run the program
currency_converter()
