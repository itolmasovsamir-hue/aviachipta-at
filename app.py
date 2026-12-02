BAGGAGE_LIMIT = 35  # kg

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

def buy_ticket(flight_id, passenger):
    for f in flights:
        if f["id"] == flight_id and f["seats"] > 0:
            f["seats"] -= 1
            tickets.append({"flight_id": flight_id, "passenger": passenger})
            print(f"Chipta rasmiylashtirildi: {passenger}")
            return
    print("Joy mavjud emas!")

buy_ticket(1, "Itolmasov Samir")

def refund_ticket(passenger):
    for t in tickets:
        if t["passenger"] == passenger:
            tickets.remove(t)
            print(f"Chipta qaytarildi: {passenger}")
            return

# Qaytarish moduli tayyor
    print("Bunday yo'lovchi nomiga chipta topilmadi!")
