def fetch_dog_data():
    try:
        import requests
    except ImportError:
        pass
    
    try:
        # First get list of dog breeds
        url = "https://api.thedogapi.com/v1/breeds"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        result = []
        for dog in data[:50]:
            result.append({
                "Name": dog.get("name"),
                "Breed Group": dog.get("breed_group", "N/A"),
                "Temperament": dog.get("temperament", "N/A"),
                "Life Span": dog.get("life_span", "N/A"),
                "Weight (kg)": dog.get("weight", {}).get("metric", "N/A"),
                "Height (cm)": dog.get("height", {}).get("metric", "N/A")
            })
        if result:
            return result
    except Exception as e:
        print(f"Error fetching dog data: {e}")
    
    # Fallback mock data
    return [
        {"Name": "Labrador Retriever", "Breed Group": "Sporting", "Temperament": "Friendly, Active, Kind", "Life Span": "10-12 years", "Weight (kg)": "25-36", "Height (cm)": "54-62"},
        {"Name": "German Shepherd", "Breed Group": "Herding", "Temperament": "Confident, Courageous, Smart", "Life Span": "9-13 years", "Weight (kg)": "22-40", "Height (cm)": "55-65"},
        {"Name": "Golden Retriever", "Breed Group": "Sporting", "Temperament": "Intelligent, Friendly, Devoted", "Life Span": "10-12 years", "Weight (kg)": "25-34", "Height (cm)": "51-61"},
        {"Name": "Bulldog", "Breed Group": "Non-Sporting", "Temperament": "Friendly, Docile, Willful", "Life Span": "8-10 years", "Weight (kg)": "18-25", "Height (cm)": "31-40"},
        {"Name": "Beagle", "Breed Group": "Hound", "Temperament": "Curious, Friendly, Merry", "Life Span": "12-15 years", "Weight (kg)": "9-11", "Height (cm)": "33-41"}
    ]
