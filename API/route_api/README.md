# The logic process
 The user gives their current location (Sharing location services or typing their current location) and their desired location (address).

 The program then finds the closest bus to their current location (pickup stop) and the closest bus stop to their desired location (dropoff stop).

 Next, the program finds which bus route has both stops and is currently running.

 Finally, the route(s) is outputted to the user.


# How to run backend
 # Downloads:
  Download FastAPI, uvicorn, and pydantic (usually insatlled with FastAPI)
  pip install fastapi uvicorn pydantic
 # Command to run
  While in the ACM project directory run:
  python3 -m venv .venv
  source .venv/bin/activate
  uvicorn API.route_api.main:app --reload


# What stuff does
  ## trip.py
   Creates TripRequest and TripRespone classes.

  ## location.py
   calculate_distance(lat1: float, long1: float, lat2: float, long2: float) -> float:  This calculates the distance between two sets of lat and long coords returns that distance in kilometers.  Used to calculate the distance from user inputted locations, (current and desired locations), to the closest bus stops, (pickup and dropoff).

   find_closest_stop(user_lat: float, user_long: float, stops_list: list[dict]) -> dict: Finds the closest stop to the user by going through each stop and calculating the distance, (by using the calculate_distance() function from above), between the user's current location and desired location in order to find pickup and dropoff stops.

  ## database.py
   get_all_stops_from_db(): Gets all the stops from the database with their latitude and longitude coordinates.

   get_next_buses_for_trip_pair(pickup_stop_name: str, dropoff_stop_name: str, trip_date: str = None): Gets the list of bus routes that have both pickup and dropoff stops in their routes.

  ## pathfinder.py
   plan_trip(user_lat: float, user_long: float, dest_lat: float, dest_long: float, trip_date: str = None) -> dict:  
   This plans the whole trip using all the other functions then returns the data.
   
  ## main.py
   Takes in user input and sends it to other functions to create trip_plan and then return it

# How to launch locally:
1. Install fastapi uvicorn and requests\
For Windows: "python -m venv myenv ; .\myenv\Scripts\Activate.ps1 ; pip install fastapi uvicorn requests"\
(If powershell is giving you issues, follow tutorials to enable scripts)

2. Go to the project root folder

3. Run command "uvicorn API.route_api.main:app --reload"