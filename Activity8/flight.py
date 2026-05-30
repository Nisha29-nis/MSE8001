# Parent class
class Flight:
    def __init__(self, flight_number, origin, destination, duration):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.duration = duration

    # Method must be OUTSIDE __init__
    def show_details(self):
        print("----- Flight Details -----")
        print(f"Flight Number: {self.flight_number}")
        print(f"Origin: {self.origin}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration} hours")


# Child class (Single Inheritance)
class DomesticFlights(Flight):
    def __init__(self, flight_number, origin, destination, duration, region, baggage):
        super().__init__(flight_number, origin, destination, duration)
        self.region = region
        self.baggage = baggage

    # Child class method
    def show_domestic(self):
        print("----- Domestic Flight Details -----")
        print(f"Region: {self.region}")
        print(f"Baggage Allowance: {self.baggage} kg")


# Create object OUTSIDE the class
flight1 = DomesticFlights(
    "NZ234",
    "Auckland",
    "Wellington",
    1.10,
    "North Island",
    23
)

# Call methods
flight1.show_details()
flight1.show_domestic()
