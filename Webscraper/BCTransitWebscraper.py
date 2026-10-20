import requests
import bs4
import json
import re
from pathlib import Path

def scrapeBCTransit():
    pass


# Takes in the link for a BC Transit page and returns the formatted stop data with no times
def scrapeBCPage(url):
    webpage = bs4.BeautifulSoup(requests.get(url).text, "html.parser")
    dataTable = webpage.find("table").find_all("tr")
    weekdays = {}
    saturdays = {}
    sundays = {}
    for i in range(1, len(dataTable)):
        stopName = dataTable[i].find_all("td")[1].find("a").text
        weekdays[stopName] = []
        saturdays[stopName] = []
        sundays[stopName] = []

    return [weekdays, saturdays, sundays]


# Grabs the timetable from a pdf document and puts the times into the dictionary
def scrapeTimetable(pdf, weekdays, saturdays, sundays):
    pass


stopList = scrapeBCPage("https://broomecountyny.gov/transit/47-Vestal-Endicott-Bus-Stops-outbound")
scrapeTimetable("47-Vestal.pdf", *stopList)