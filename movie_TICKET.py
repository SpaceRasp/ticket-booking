""" Movie Ticket Booking System
#Description:
 Book tickets for movies, track seat availability.
Classes:
Movie: title, time,total_seats
(another variable inside constructor: seats_available)
Customer: name, contact
Theatre: manages movies and bookings
#Concepts Covered: Real-time updates, availability logic, object composition.
"""
class Movie:
    def __init__(self, title, time, total_seats):
        self.title = title
        self.time = time
        self.total_seats = total_seats
        self.seats_available = total_seats 

    def book_seat(self, num_seats):
        if self.seats_available >= num_seats:
           self.seats_available -= num_seats
           return True
        return False
    
class customer:
    def __init__(self, name, contact):
        self.name = name
        self.contact = contact

class theater:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)
        print("Movie added")

    def show_movies(self):
        if len(self.movies) == 0:
            print("'No movies available")
        else:
            for i in self.movies:
                print(i)
    

    

    

        
        
        