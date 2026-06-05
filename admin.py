class Admin:
    def __init__(self, vehicles):
        self.vehicles = vehicles

    def add_vehicle(self, vehicle_id, vehicle_type, brand, rent_price):
        self.vehicles[vehicle_id] = {
            "type": vehicle_type,
            "brand": brand,
            "rent_price": rent_price,
            "available": True
        }
        print("Vehicle added successfully!")

    def view_inventory(self):
        print("\n----- Vehicle Inventory -----")

        if not self.vehicles:
            print("No vehicles available.")
            return

        for v_id, details in self.vehicles.items():
            status = "Available" if details["available"] else "Rented"

            print(
                f"ID: {v_id} | "
                f"Type: {details['type']} | "
                f"Brand: {details['brand']} | "
                f"Rent: ₹{details['rent_price']} | "
                f"Status: {status}"
            )