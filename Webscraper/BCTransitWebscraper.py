import requests
import bs4
import json
import re
from pathlib import Path

parentDir = str(Path(__file__).resolve().parent.parent)
browserHeaders = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36"
    }
aliasMap = {}


def scrapeBCTransit():
    pass


# Takes in the link for a BC Transit page and returns the formatted stop data with no times
def scrapeBCPage(url):
    webpage = bs4.BeautifulSoup(requests.get(url, headers=browserHeaders).text, "html.parser")
    dataTable = webpage.find("table").find_all("tr")
    weekdays = {}
    saturdays = {}
    sundays = {}
    for i in range(1, len(dataTable)):
        stopCel = dataTable[i].find_all("td")[1]
        if stopCel.find('a') is not None:
            stopName = stopCel.find('a').text
        else:
            stopName = stopCel.text
        print(stopName)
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
    for i in range(1, len(headers)-1):
        stop = str(headers[i].string)
        if stop in stops:
            columnToStop[i] = stop
        elif stop in aliasMap:
            columnToStop[i] = aliasMap[stop]
        else:
            columnToStop[i] = input("Need mapping for " + stop + ": ")
            aliasMap[stop] = columnToStop[i]

        if columnToStop[i] not in stops:
            stops[columnToStop[i]] = []

    # Add time data
    if dataTable is not None:
        dataRows = dataTable.find("tbody").find_all('tr')
        for row in dataRows:
            timeData = row.find_all('td')
            for i in range(1, len(timeData)-1):
                time = timeData[i].find(string = True, recursive = False)
                stops[columnToStop[i]].append(time.strip() if time is not None else None)
    print(stops)


stopList = scrapeBCPage("https://broomecountyny.gov/transit/3-park-ave-stops-inb/")
scrapeTimetable("https://broomecountyny.gov/transit/3-park-ave-monday-friday/", stopList[0])