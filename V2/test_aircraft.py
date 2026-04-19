from V2.aircraft import *
from V1.airport import *
airports = LoadAirports("../V1/Airports.txt")
aircrafts = LoadArrivals("./Arrivals.txt")
MapFlights(aircrafts, airports)