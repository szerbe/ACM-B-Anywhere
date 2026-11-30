import requests
import bs4
import json
import re
from pathlib import Path

parentDir = str(Path(__file__).resolve().parent.parent)
browserHeaders = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36"
    }
aliasMap = {'General Hospital': 'Park/General Hospital', 'BU Mohawk': 'BU Mohawk Bldg', 'Mohawk Bldg': 'BU Mohawk Bldg', 'Prospect & Glenwood': 'Glenwood / Prospect', 'Oakdale Mall': 'Oakdale Mall/Arby’s', 'Prospect/ Glenwood': 'Glenwood / Prospect', 'Oakdale Commons': 'Oakdale Commons', 'SUNY Broome': 'S College Dr/Lot 1', 'Park & Ride': 'Chenango Park & Ride', 'Conklin & Tompkins': 'Conklin/Tompkins', 'Saratoga Terrace': 'Montour/Saratoga', 'James & S. Wash': 'James/ S. Washington', 'Ross Park': 'Ross Park Zoo', 'Bing General': 'Park/General Hospital', 'Junction': 'BC Junction 15 Leroy St', 'Floral & Burbank': 'Burbank/Floral', 'BU Union': 'BU Union', 'B.U. Union': 'BU Union', 'B.C. Junction': 'BC Junction', 'SUNY': 'BU Union', 'Main/ Floral': 'Floral/ Main'}
routeMap = json.load(file)

def scrapeBCTransit():
    for route in routeMap:
        print("Scanning:", route)
        scanRoute(route)
        print(aliasMap)

# Looks in the link dictionary and scans a given route
def scanRoute(route):
    linkDict = routeMap[route]
    if "Stops" in linkDict:
        stopsList = scrapeBCPage(linkDict["Stops"])
    else:
        stopsList = scrapeBCPage(linkDict["Inbound"])
        stopsList2 = scrapeBCPage(linkDict["Outbound"])
        for key in stopsList2[0]:
            if key not in stopsList[0]:
                stopsList[0][key] = []
                stopsList[1][key] = []
                stopsList[2][key] = []
    if "Weekday" in linkDict:
        scrapeTimetable(linkDict["Weekday"], stopsList[0])
        writeData(route, "BCTransit", stopsList[0], ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
    if "Saturday" in linkDict:
        scrapeTimetable(linkDict["Saturday"], stopsList[1])
        writeData(route, "BCTransit", stopsList[1], ["Saturday"])
    if "Sunday" in linkDict:
        scrapeTimetable(linkDict["Sunday"], stopsList[2])
        writeData(route, "BCTransit", stopsList[2], ["Sunday"])


# Takes in the link for a BC Transit page and returns the formatted stop data with no times
def scrapeBCPage(url):
    webpage = bs4.BeautifulSoup(requests.get(url, headers=browserHeaders).text, "html.parser")
    dataTable = webpage.find("table").find_all("tr")
    weekdays = {}
    saturdays = {}
    sundays = {}
    for i in range(1, len(dataTable)):
        if (len(dataTable[i].find_all("td")) > 1):
            stopCel = dataTable[i].find_all("td")[1]
            if stopCel.find('a') is not None:
                stopName = stopCel.find('a').text
            else:
                stopName = stopCel.text
            weekdays[stopName] = []
            saturdays[stopName] = []
            sundays[stopName] = []

    return [weekdays, saturdays, sundays]


# Grabs the timetable from the bc transit website and syncs the data with the stops
def scrapeTimetable(url, stops):
    webpage = bs4.BeautifulSoup(requests.get(url, headers=browserHeaders).text, "html.parser")
    dataTable = webpage.find("table")
    columnToStop = {}
    headers = dataTable.find("tr").find_all("th")
    # Map the names in the time schedule to the ones in the stops
    for i in range(0, len(headers)):
        stop = str(headers[i].string)
        if stop in stops:
            columnToStop[i] = stop
        elif stop in aliasMap:
            columnToStop[i] = aliasMap[stop]
        else:
            inline = input("Need mapping for " + stop + ": ")
            if inline != "":
                columnToStop[i] = inline
                aliasMap[stop] = inline

        if i in columnToStop and columnToStop[i] not in stops:
            stops[columnToStop[i]] = []

    # Add time data
    if dataTable is not None:
        dataRows = dataTable.find("tbody").find_all('tr')
        for row in dataRows:
            timeData = row.find_all('td')
            for i in range(0, len(timeData)):
                if i in columnToStop:
                    time = timeData[i].find(string = True, recursive = False)
                    stops[columnToStop[i]].append(time.strip() if time is not None else None)


# Write the data to a .json file in a nice format
def writeData(title, source, stops, days):
    for day in days:
        with open(str(parentDir)+"/Routes/"+day+"/"+title+".json", 'w') as file:
            data = {
                "Route Name": title,
                "Source": source,
                "Schedule": stops,
            }
            json.dump(data, file, indent=4)


scrapeBCTransit()