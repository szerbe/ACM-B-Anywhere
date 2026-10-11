import requests
import bs4
import json

# Scrapes the schedule data from the OCCT url and returns as a dictionary
def scrapeOCCT(url):
    # Formate the url and get the correct element
    url = "https://" + url.lstrip("https://")
    webpage = bs4.BeautifulSoup(requests.get(url).text, 'html.parser')
    title = webpage.find("div", class_="page-header-title").find("h1").string
    info = webpage.find("div", class_="card")
    weekdayMap = {}
    weekendMap = {}

    # Add each stop to the schedule dictionary
    stopInfo = info.find("div", class_="stop-scroll")
    for stop in stopInfo.find_all("a"):
        weekdayMap[stop.string] = []
        weekendMap[stop.string] = []

    # Add the schedule data for stops that have it
    scheduleInfo = info.find("div", id="oc-wkd").find("table", class_="sched-table")
    columnToStop = {}
    headers = scheduleInfo.find("thead").find_all("th")
    for i in range(len(headers)):
        stop = headers[i].string
        if stop not in weekdayMap:
            columnToStop[i] = input("Need mapping for " + stop.string + ": ")
        else:
            columnToStop[i] = stop.string

    # Add time data for weekdays
    dataRows = scheduleInfo.find("tbody").find_all('tr')
    for row in dataRows:
        timeData = row.find_all('td')
        for i in range(len(timeData)):
            weekdayMap[columnToStop[i]].append(timeData[i].string)

    # Add time data for weekends
    scheduleInfo = info.find("div", id="oc-wkn").find("table", class_="sched-table")
    dataRows = scheduleInfo.find("tbody").find_all('tr')
    for row in dataRows:
        timeData = row.find_all('td')
        for i in range(len(timeData)):
            weekendMap[columnToStop[i]].append(timeData[i].string)

    return {
        "Route Name": title,
        "Source": "OCCT",
        "Weekdays": weekdayMap,
        "Weekends": weekendMap,

    }


print(scrapeOCCT("https://occtransport.org/routes/oc.html"))