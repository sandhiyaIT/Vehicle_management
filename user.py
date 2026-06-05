class User:
    def __init__(self, users, vehicles):
        self.users = users
        self.vehicles = vehicles

    def add_customer(self, customer_id, name):
        self.users[customer_id] = {
            "name": name,
            "rented_vehicle": None
        }

        print("Customer added successfully!")

    def view_available_vehicles(self):
        print("\n----- Available Vehicles -----")

        found = False

        for v_id, details in self.vehicles.items():
            if details["available"]:
                print(
                    f"ID: {v_id} | "
                    f"Type: {details['type']} | "
                    f"Brand: {details['brand']} | "
                    f"Rent: ₹{details['rent_price']}"
                )
                found = True

        if not found:
            print("No vehicles available.")

    def rent_vehicle(self, customer_id, vehicle_id):

        if customer_id not in self.users:
            print("Customer ID not found.")
            return

        if vehicle_id not in self.vehicles:
            print("Vehicle ID not found.")
            return

        if not self.vehicles[vehicle_id]["available"]:
            print("Vehicle already rented.")
            return

        self.vehicles[vehicle_id]["available"] = False
        self.users[customer_id]["rented_vehicle"] = vehicle_id

        print("Vehicle rented successfully!")

    def return_vehicle(self, customer_id):

        if customer_id not in self.users:
            print("Customer ID not found.")
            return

        vehicle_id = self.users[customer_id]["rented_vehicle"]

        if vehicle_id is None:
            print("No vehicle rented by this customer.")
            return

        self.vehicles[vehicle_id]["available"] = True
        self.users[customer_id]["rented_vehicle"] = None

        print("Vehicle returned successfully!")