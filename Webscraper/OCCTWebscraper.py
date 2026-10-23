import requests
import bs4
import json
import re
from pathlib import Path

parentDir = Path(__file__).resolve().parent.parent
# Stores the map from the names in the schedule to the route names
aliasMap = {'Depart Union': 'University Union', 'Floral & Main': 'Floral Ave & Main St', 'Main & Murray': 'Murray Street', 'Arrive UDC': 'University Downtown Center', 'Depart UDC': 'University Downtown Center', 'Arrive BU': 'University Union', 'Riverside & Columbus': 'Columbus Place', 'Leroy & Murray': 'Murray Street', 'None': 'University Union', 'Conklin & S Washington St.': 'South Washington Street', 'Tompkins & Conklin': 'Tompkins St & Conklin Av', 'BC Junction': 'BC Junction / Henry & Chenango Streets', 'Depart Mohawk': 'Mohawk', 'UClub': 'UClub / University Plaza (Bus Shelter)', 'Washington & Lehigh': 'Washington Dr & Lehigh Av', 'ITC': 'Innovative Technologies Complex (ITC)', 'Meadows & Hayes': 'Hayes', 'Arrive Mohawk': 'Mohawk', 'Leaves Mohawk': 'Mohawk', 'Returns to Lower Campus': 'Hinman / Academic A', 'Town Square Mall / Walmart': 'Walmart / Town Square Mall Stop #2', 'Arrive Union': 'University Union'}
daysOfWeek = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


# Scrapes the entire OCCT website and stores routes as .json files
def scrapeOCCT():
    baseURL = "https://occtransport.org/"
    webpage = bs4.BeautifulSoup(requests.get(baseURL + "index.html").text, 'html.parser')
    routes = webpage.find("div", class_="route-grid")
    for route in routes.find_all("a"):
        routeName = str(route.find("span", class_="route-row-name").string)
        print("Scraping", routeName)
        if routeName not in ("Downtown Express", "ITC-Campus Shuttle", "Residential-ITC-UClub"):
            scrapeOCCTPage(baseURL + route['href'])

        print(aliasMap)


# Scrapes the schedule data from an OCCT url and stores in .json files
def scrapeOCCTPage(url):
    # Formate the url and get the correct element
    url = "https://" + url.lstrip("https://")
    webpage = bs4.BeautifulSoup(requests.get(url).text, 'html.parser')
    title = webpage.find("div", class_="page-header-title").find("h1").string
    info = webpage.find("div", class_="card")

    # If the route is one-way
    if info.find("div", id="reg-out") is None: 
        maps = scrapeOCCTSection(info)
        writeData(title, "OCCT", maps[0], maps[1])

    # If there is both outbound and inbound but no late nite
    else:
        outMaps = scrapeOCCTSection(info.find("div", id="reg-out"))
        inMaps = scrapeOCCTSection(info.find("div", id="reg-in"))
        writeData(title + " Inbound", "OCCT", inMaps[0], inMaps[1])
        writeData(title + " Outbound", "OCCT", outMaps[0], outMaps[1])

    # If there is a late nite service
    if info.find("div", id="ln-out") is not None:
        outMaps = scrapeLNOCCTSection(info.find("div", id="ln-out"))
        inMaps = scrapeLNOCCTSection(info.find("div", id="ln-in"))
        writeData(title + " Late Nite Inbound", "OCCT", inMaps[0], inMaps[1])
        writeData(title + " Late Nite Outbound", "OCCT", outMaps[0], outMaps[1])


# Write the data to a .json file in a nice format
def writeData(title, source, weekdays, weekend):
    for i in range(0, 5):
        day = daysOfWeek[i]
        with open(str(parentDir)+"/Routes/"+day+"/"+title+".json", 'w') as file:
            data = {
                "Route Name": title,
                "Source": source,
                "Schedule": weekdays,
            }
            json.dump(data, file, indent=4)
    for i in range(5, 7):
        day = daysOfWeek[i]
        with open(str(parentDir)+"/Routes/"+day+"/"+title+".json", 'w') as file:
            data = {
                "Route Name": title,
                "Source": source,
                "Schedule": weekend,
            }
            json.dump(data, file, indent=4)


# Scrapes the info from a given section of an OCCT webpage
def scrapeOCCTSection(info):
    weekdayMap = {}
    weekendMap = {}

    # Add each stop to the schedule dictionary
    stopInfo = info.find("div", class_="stop-scroll")
    for stop in stopInfo.find_all("a"):
        weekdayMap[stop.string] = []
        weekendMap[stop.string] = []

    # Add the schedule data for stops that have it
    scheduleInfo = info.find("div", id=re.compile(r"-wkd$")).find("table", class_="sched-table")
    columnToStop = {}
    headers = scheduleInfo.find("thead").find_all("th")
    for i in range(len(headers)):
        stop = str(headers[i].string)
        if stop in weekdayMap:
            columnToStop[i] = stop
        elif stop in aliasMap:
            columnToStop[i] = aliasMap[stop]
        else:
            columnToStop[i] = input("Need mapping for " + stop + ": ")
            aliasMap[stop] = columnToStop[i]

        if columnToStop[i] not in weekdayMap:
            weekdayMap[columnToStop[i]] = []
            weekendMap[columnToStop[i]] = []

    # Add time data for weekdays
    if scheduleInfo is not None:
        dataRows = scheduleInfo.find("tbody").find_all('tr')
        for row in dataRows:
            timeData = row.find_all('td')
            for i in range(len(timeData)):
                weekdayMap[columnToStop[i]].append(timeData[i].find(string = True, recursive = False).strip())

    # Add time data for weekends
    scheduleInfo = info.find("div", id=re.compile(r"-wkn$")).find("table", class_="sched-table")
    if scheduleInfo is not None:
        dataRows = scheduleInfo.find("tbody").find_all('tr')
        for row in dataRows:
            timeData = row.find_all('td')
            for i in range(len(timeData)):
                weekendMap[columnToStop[i]].append(timeData[i].find(string = True, recursive = False).strip())

    return [weekdayMap, weekendMap]


# Scrapes the info from a given section of an OCCT webpage
def scrapeLNOCCTSection(info):
    weekdayMap = {}
    weekendMap = {}

    # Add each stop to the schedule dictionary
    stopInfo = info.find("div", class_="stop-scroll")
    for stop in stopInfo.find_all("a"):
        weekendMap[stop.string] = []

    # Add the schedule data for stops that have it
    scheduleInfo = info.find("table", class_="sched-table")
    columnToStop = {}
    headers = scheduleInfo.find("thead").find_all("th")
    for i in range(len(headers)):
        stop = str(headers[i].string)
        if stop in weekdayMap:
            columnToStop[i] = stop
        elif stop in aliasMap:
            columnToStop[i] = aliasMap[stop]
        else:
            columnToStop[i] = input("Need mapping for " + stop + ": ")
            aliasMap[stop] = columnToStop[i]

        if columnToStop[i] not in weekdayMap:
            weekdayMap[columnToStop[i]] = []
            weekendMap[columnToStop[i]] = []

    if scheduleInfo is not None:
        dataRows = scheduleInfo.find("tbody").find_all('tr')
        for row in dataRows:
            timeData = row.find_all('td')
            for i in range(len(timeData)):
                weekendMap[columnToStop[i]].append(timeData[i].find(string = True, recursive = False).strip())

    return [weekdayMap, weekendMap]


# Combines two maps into one
def combineMaps(map1, map2):
    outMap = {}
    for key in map1:
        outMap[key] = map1[key]
    for key in map2:
        if key in outMap:
            outMap[key] += map2[key]
        else:
            outMap[key] = map2[key]
    return outMap


#scrapeOCCTPage("https://occtransport.org/routes/udc.html")
scrapeOCCT()
