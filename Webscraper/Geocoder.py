import json
import re
from pathlib import Path
from latlng import LatlngClient

parentDir = Path(__file__).resolve().parent.parent
daysOfWeek = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
client = LatlngClient(api_key="latlng_ngcspjtcw9naxzuqspfmg7zrbp8e1j2n")

# Returns a list of all the stops in the database
def getAllStops():
    stopData = []
    for day in daysOfWeek:
        for file in Path(str(parentDir)+"/Routes/"+day).iterdir():
            with open(file) as f:
                route = json.load(f)
                for stop in route["Schedule"]:
                    if stop not in stopData:
                        stopData.append(stop)
    return stopData


# Gets all the stops in the database and adds latitude and longitude using google maps api
def main():
    stopList = getAllStops()
    stopDict = {}
    for stop in stopList:
        results = client.geocode(stop + ", Broome County, New York")
        if results.first is not None:
            stopDict[stop] = (results.first.lat, results.first.lon)
        else:
            stopDict[stop] = (None, None)
        print(stop, stopDict[stop])

    with open(str(parentDir)+"/Routes/Stops.json", 'w') as f:
        json.dump(stopDict, f, indent=4)

# Gets all the stops in the database, cleans them, and saves them in their original files
def clean():
    for day in daysOfWeek:
        for file in Path(str(parentDir)+"/Routes/"+day).iterdir():
            with open(file, 'r') as f:
                print(file)
                newDict = {}
                route = json.load(f)
                for stop in route["Schedule"]:
                    newStop = formatString(stop)
                    newDict[newStop] = route["Schedule"][stop]
                route["Schedule"] = newDict
            with open(file, 'w') as f:
                json.dump(route, f, indent=4)

def formatString(s):
    return re.sub(r"\([^()]*\)", "", s.replace(" / ", " & ").replace("/ ", " & ").replace(" /", " & ").replace("/", " & ").replace("-", " & ").replace(r"\*", ""))

main()