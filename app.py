BAGGAGE_LIMIT = 20  # kg

flights = [
    {"id": 1, "route": "Samarqand - Toshkent", "price": 450000, "seats": 10},
    {"id": 2, "route": "Toshkent - Istanbul", "price": 3200000, "seats": 5}
]

tickets = []

if __name__ == "__main__":
    print(f"Aviachipta AT ishga tushdi. Bagaj limiti: {BAGGAGE_LIMIT} kg")

def show_flights():
    for f in flights:
        print(f"ID: {f['id']} | {f['route']} | Narx: {f['price']} so'm | Joy: {f['seats']}")

show_flights()
