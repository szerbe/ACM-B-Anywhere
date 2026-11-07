import requests
import bs4
import json
import re
from pathlib import Path
import pdfplumber
import pandas as pd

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


# Grabs the timetable from a pdf document and puts the times into the dictionary
def scrapeTimetable(pdf, weekdays, saturdays, sundays):
    pass


#stopList = scrapeBCPage("https://broomecountyny.gov/transit/3-park-ave-stops-otb/")
#scrapeTimetable("3-Park-Ave", *stopList)

# Open the PDF and extract tables
with pdfplumber.open("financial_report.pdf") as pdf:
    for i, page in enumerate(pdf.pages):
        tables = page.extract_tables()
        for table in tables:
            # Convert to a Pandas DataFrame
            df = pd.DataFrame(table)
            print(f"Page {i+1} Table:")
            print(df)