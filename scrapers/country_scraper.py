def fetch_countries_data():
    try:
        import requests
    except ImportError:
        pass
    
    try:
        url = "https://restcountries.com/v3.1/all"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        result = []
        for country in data[:50]:
            currencies = []
            if country.get("currencies"):
                for currency_code, currency_info in country.get("currencies").items():
                    currencies.append(f"{currency_info.get('name')} ({currency_code})")
            
            languages = []
            if country.get("languages"):
                languages = list(country.get("languages").values())
            
            result.append({
                "Name": country.get("name", {}).get("common"),
                "Population": country.get("population"),
                "Region": country.get("region"),
                "Capital": country.get("capital", ["N/A"])[0] if country.get("capital") else "N/A",
                "Currencies": ", ".join(currencies[:2]),
                "Languages": ", ".join(languages[:2])
            })
        if result:
            return result
    except Exception as e:
        print(f"Error fetching countries data: {e}")
    
    # Fallback mock data
    return [
        {"Name": "United States", "Population": 331002651, "Region": "Americas", "Capital": "Washington, D.C.", "Currencies": "United States dollar (USD)", "Languages": "English"},
        {"Name": "India", "Population": 1380004385, "Region": "Asia", "Capital": "New Delhi", "Currencies": "Indian rupee (INR)", "Languages": "Hindi, English"},
        {"Name": "China", "Population": 1439323776, "Region": "Asia", "Capital": "Beijing", "Currencies": "Renminbi (CNY)", "Languages": "Chinese"},
        {"Name": "Germany", "Population": 83783942, "Region": "Europe", "Capital": "Berlin", "Currencies": "Euro (EUR)", "Languages": "German"},
        {"Name": "Brazil", "Population": 212559417, "Region": "Americas", "Capital": "Brasília", "Currencies": "Brazilian real (BRL)", "Languages": "Portuguese"}
    ]
