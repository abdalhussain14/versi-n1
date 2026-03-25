from V1.airport import *
airports = LoadAirports("Airports.txt")
print(airports)
AddAirport(airports, Airport("OXMC", -12.231, -22.2131313))
print(airports)
RemoveAirport(airports, "OXMC")
print(airports)