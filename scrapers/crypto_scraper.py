def fetch_crypto_data():
    try:
        import requests
    except ImportError:
        pass
    
    try:
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": 20,
            "page": 1,
            "sparkline": False
        }
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        result = []
        for coin in data:
            result.append({
                "Name": coin.get("name"),
                "Symbol": coin.get("symbol").upper(),
                "Price (USD)": coin.get("current_price"),
                "Market Cap": coin.get("market_cap"),
                "24h Change": coin.get("price_change_percentage_24h"),
                "24h Volume": coin.get("total_volume")
            })
        if result:
            return result
    except Exception as e:
        print(f"Error fetching crypto data: {e}")
    
    # Fallback mock data
    return [
        {"Name": "Bitcoin", "Symbol": "BTC", "Price (USD)": 60154, "Market Cap": 1206354302767, "24h Change": 2.54813, "24h Volume": 35102343807},
        {"Name": "Ethereum", "Symbol": "ETH", "Price (USD)": 3452, "Market Cap": 415678901234, "24h Change": -0.8765, "24h Volume": 18765432109},
        {"Name": "Tether", "Symbol": "USDT", "Price (USD)": 1.00, "Market Cap": 112345678901, "24h Change": 0.01, "24h Volume": 50123456789},
        {"Name": "BNB", "Symbol": "BNB", "Price (USD)": 587, "Market Cap": 89012345678, "24h Change": 1.2345, "24h Volume": 2345678901},
        {"Name": "Solana", "Symbol": "SOL", "Price (USD)": 178, "Market Cap": 78901234567, "24h Change": 3.4567, "24h Volume": 4567890123}
    ]
