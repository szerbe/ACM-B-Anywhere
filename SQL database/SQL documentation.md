This file contains the documentation for how SQL is used.

We're using SQL Lite

main.db is the main database. It contains the following tables:

Routes: contains all of the routes and their colors
    Columns: Name, Abbv, Host, ID, Red, Green, Blue

Stops: contains all of the bus stops and their locations, but not when the busses visit each stop
    Columns: Name, Lat, Long, ID

Trips: contains the info about when the bus visits each stop
    Columns: Time, Stop_ID, Route_ID, ID, Sun, Mon, Tues, Wed, Thurs, Fri, Sat

Note: whenever you add a column or table, add it to the list in SQL_injection_guard.py