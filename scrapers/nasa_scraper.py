def fetch_nasa_data():
    try:
        import requests
    except ImportError:
        pass
    
    try:
        # NASA APOD (Astronomy Picture of the Day) - last 10 days
        url = "https://api.nasa.gov/planetary/apod"
        params = {
            "api_key": "DEMO_KEY",
            "count": 10
        }
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        result = []
        for item in data:
            result.append({
                "Title": item.get("title"),
                "Date": item.get("date"),
                "Explanation": item.get("explanation")[:100] + "..." if len(item.get("explanation", "")) > 100 else item.get("explanation"),
                "Media Type": item.get("media_type"),
                "URL": item.get("url")
            })
        if result:
            return result
    except Exception as e:
        print(f"Error fetching NASA data: {e}")
    
    # Fallback mock data
    return [
        {"Title": "Spiral Galaxy NGC 1512: The Inner Ring", "Date": "2017-08-07", "Explanation": "Most galaxies don't have any rings -- why does this galaxy have two?", "Media Type": "image", "URL": "https://apod.nasa.gov/apod/image/1708/NGC1512inner_Hubble_960.jpg"},
        {"Title": "The Moons of Jupiter", "Date": "2023-06-15", "Explanation": "Jupiter's four largest moons, the Galilean satellites, shine brightly.", "Media Type": "image", "URL": "https://apod.nasa.gov/apod/image/2306/jupitermoons_voyager_960.jpg"},
        {"Title": "Orion Nebula in Infrared", "Date": "2022-12-01", "Explanation": "The Orion Nebula is one of the most studied star-forming regions.", "Media Type": "image", "URL": "https://apod.nasa.gov/apod/image/2212/orion_jwst_960.jpg"},
        {"Title": "Aurora Over Iceland", "Date": "2024-03-20", "Explanation": "Beautiful aurora borealis dances across the Icelandic sky.", "Media Type": "image", "URL": "https://apod.nasa.gov/apod/image/2403/aurora_iceland_960.jpg"},
        {"Title": "The Andromeda Galaxy", "Date": "2021-09-10", "Explanation": "Our nearest major galactic neighbor is 2.5 million light-years away.", "Media Type": "image", "URL": "https://apod.nasa.gov/apod/image/2109/andromeda_hubble_960.jpg"}
    ]
