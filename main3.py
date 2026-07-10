#Vehicle Rental

# Base Class
class Vehicle:

    # Constructor
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    # Calculate rental amount
    def calculate_rental(self, days):
        return self.rental_rate * days


# Car class
class Car(Vehicle):

    # Rental calculation for car
    def calculate_rental(self, days):
        return self.rental_rate * days


# Bike class
class Bike(Vehicle):

    # Rental with 10% discount
    def calculate_rental(self, days):
        return self.rental_rate * days * 0.9


# Truck class
class Truck(Vehicle):

    # Rental with extra charge
    def calculate_rental(self, days):
        return (self.rental_rate * days) + 1000


# Create vehicle objects
car = Car("Swift", 1500)
bike = Bike("Honda", 500)
truck = Truck("Tata", 3000)

# Display rental amounts
print("Car Rent:", car.calculate_rental(3))
print("Bike Rent:", bike.calculate_rental(3))
print("Truck Rent:", truck.calculate_rental(3))