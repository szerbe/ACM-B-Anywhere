import requests
import bs4
import json
import re

# Scrapes data from the entire OCCT website and saves it in the routes folder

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

    # If there is both outbound and inbound
    else:
        outMaps = scrapeOCCTSection(info.find("div", id="reg-out"))
        inMaps = scrapeOCCTSection(info.find("div", id="reg-in"))
        writeData(title + " Inbound", "OCCT", inMaps[0], inMaps[1])
        writeData(title + " Outbound", "OCCT", outMaps[0], outMaps[1])

# Write the data to a .json file in a nice format
def writeData(title, source, weekdays, weekends):
    with open("../Routes/"+title+".json", 'w') as file:
        data = {
            "Route Name": title,
            "Source": source,
            "Weekdays": weekdays,
            "Weekends": weekends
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
        if stop not in weekdayMap:
            columnToStop[i] = input("Need mapping for " + stop + ": ")
            if columnToStop[i] not in weekdayMap:
                weekdayMap[columnToStop[i]] = []
                weekendMap[columnToStop[i]] = []
        else:
            columnToStop[i] = stop

    # Add time data for weekdays
    dataRows = scheduleInfo.find("tbody").find_all('tr')
    for row in dataRows:
        timeData = row.find_all('td')
        for i in range(len(timeData)):
            weekdayMap[columnToStop[i]].append(timeData[i].find(string = True, recursive = False).strip())

    # Add time data for weekends
    scheduleInfo = info.find("div", id=re.compile(r"-wkn$")).find("table", class_="sched-table")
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

print(scrapeOCCTPage("https://occtransport.org/routes/ms.html"))