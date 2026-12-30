class Car:
    # Part A: Initialize car attributes
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    # Part B: Add a new service record
    def add_service(self, service_mileage):
        if not self.service_history:
            self.service_history.append(service_mileage)
            print("First service record added successfully.")

        elif service_mileage > self.service_history[-1]:
            self.service_history.append(service_mileage)
            print("Service record added successfully.")

        else:
            print("Error: Service mileage must be greater than the last recorded service.")

    # Part C: Check whether the car needs service
    def needs_service(self):
        if not self.service_history:
            return True

        last_service = self.service_history[-1]
        distance = self.mileage - last_service

        return distance > 10000

    # Part D: Display car information
    def __str__(self):
        return (
            f"Brand: {self.brand}\n"
            f"Model: {self.model}\n"
            f"Year: {self.year}\n"
            f"Current mileage: {self.mileage} km\n"
            f"Service history: {self.service_history}"
        )

    # Part E: Compare two cars
    def __eq__(self, other):
        if not isinstance(other, Car):
            return False

        return self.brand == other.brand and self.model == other.model


# Part F: Create two car objects

car1 = Car("Toyota", "Corolla", 2020, 85000)
car2 = Car("Toyota", "Corolla", 2022, 92000)

# Add service records for the first car
print("Adding services for Car 1:")
car1.add_service(60000)
car1.add_service(75000)
car1.add_service(70000)

print("\nAdding services for Car 2:")
car2.add_service(70000)
car2.add_service(80000)

# Display car information
print("\n========== CAR 1 ==========")
print(car1)

print("\n========== CAR 2 ==========")
print(car2)

# Compare the two cars
print("\n========== COMPARISON ==========")
print("Are the two cars equal?", car1 == car2)

# Check service requirements
print("\n========== SERVICE STATUS ==========")
print("Does Car 1 need service?", car1.needs_service())
print("Does Car 2 need service?", car2.needs_service())
