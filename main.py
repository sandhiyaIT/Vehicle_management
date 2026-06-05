from src.admin import Admin
from src.user import User
from src.Utility import choice_template

vehicles = {}
users = {}

admin = Admin(vehicles)
user = User(users, vehicles)


def main():

    while True:

        print("\n===== Vehicle Management System =====")
        print("1. Admin Panel")
        print("2. User Panel")
        print("3. Exit")

        choice = input("Enter choice: ")

        # ADMIN PANEL
        if choice == "1":

            while True:

                print("\n----- Admin Panel -----")
                print("1. Add Vehicle")
                print("2. View Inventory")
                print("3. Back")

                admin_choice = input("Enter choice: ")

                if admin_choice == "1":

                    vehicle_id = input("Enter Vehicle ID: ")
                    vehicle_type = input("Enter Vehicle Type: ")
                    brand = input("Enter Brand: ")
                    rent_price = float(input("Enter Rent Price: "))

                    admin.add_vehicle(
                        vehicle_id,
                        vehicle_type,
                        brand,
                        rent_price
                    )

                elif admin_choice == "2":
                    admin.view_inventory()

                elif admin_choice == "3":
                    break

                else:
                    print("Invalid Choice!")

        # USER PANEL
        elif choice == "2":

            while True:

                print("\n----- User Panel -----")
                print("1. Add Customer")
                print("2. View Available Vehicles")
                print("3. Rent Vehicle")
                print("4. Return Vehicle")
                print("5. Back")

                user_choice = input("Enter choice: ")

                if user_choice == "1":

                    customer_id = input("Enter Customer ID: ")
                    name = input("Enter Customer Name: ")

                    user.add_customer(customer_id, name)

                elif user_choice == "2":
                    user.view_available_vehicles()

                elif user_choice == "3":

                    customer_id = input("Enter Customer ID: ")
                    vehicle_id = input("Enter Vehicle ID: ")

                    user.rent_vehicle(customer_id, vehicle_id)

                elif user_choice == "4":

                    customer_id = input("Enter Customer ID: ")

                    user.return_vehicle(customer_id)

                elif user_choice == "5":
                    break

                else:
                    print("Invalid Choice!")

        elif choice == "3":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


main()