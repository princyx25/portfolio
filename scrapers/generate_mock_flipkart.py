import csv
import os

def generate_mock_data():
    # Mock data
    data = [
        {"Brand": "Nike", "Title": "Nike Air Zoom Running Shoes", "Price": "₹4,999", "Discount": "30% off"},
        {"Brand": "Adidas", "Title": "Adidas Ultraboost Sneakers", "Price": "₹7,999", "Discount": "25% off"},
        {"Brand": "Puma", "Title": "Puma RS-X Casual Shoes", "Price": "₹5,499", "Discount": "35% off"},
        {"Brand": "Reebok", "Title": "Reebok Nano Training Shoes", "Price": "₹4,299", "Discount": "40% off"},
        {"Brand": "New Balance", "Title": "New Balance 574 Sneakers", "Price": "₹5,999", "Discount": "20% off"},
        {"Brand": "Sparx", "Title": "Sparx Sport Running Shoes", "Price": "₹1,299", "Discount": "55% off"},
        {"Brand": "Bata", "Title": "Bata Casual Loafers", "Price": "₹2,499", "Discount": "45% off"},
        {"Brand": "Woodland", "Title": "Woodland Hiking Boots", "Price": "₹3,999", "Discount": "30% off"},
        {"Brand": "Red Tape", "Title": "Red Tape Casual Sneakers", "Price": "₹1,799", "Discount": "50% off"},
        {"Brand": "Crocs", "Title": "Crocs Classic Clogs", "Price": "₹3,199", "Discount": "35% off"}
    ]
    
    # Write to CSV
    csv_path = os.path.join("static", "datasets", "flipkart_selenium.csv")
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Brand", "Title", "Price", "Discount"])
        writer.writeheader()
        writer.writerows(data)
    
    print("Mock Flipkart data generated! Rows saved:", len(data))

if __name__ == "__main__":
    generate_mock_data()
