#Adrien Campbell Python. Get earthquake significance data from JSON and print statistics

import json
import urllib.request
import statistics

#write a function that puts earthquake sig values into a dictionary
def buildSigDict(earthquakeData):
    sigDict = {}
    #gets the list of earthquakes from the JSON data
    earthquakes = earthquakeData.get('features')
    key = 0
    #loops through each earthquake and grabs its sig value
    for earthquake in earthquakes:
        properties = earthquake.get('properties')
        sig = properties.get('sig')
        #only adds sig if it is not None
        if sig is not None:
            key = key + 1
            sigDict[key] = [sig]
    return sigDict

#write a function that pulls the sig values out of the dictionary into a list
def makeSigListFromDict(sigDict):
    sigList = []
    for key in sigDict:
        sigList.append(sigDict[key][0])
    return sigList

#main function to load the data, calculate stats, and print the results
def main():
    #this is the url for the earthquake JSON data
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_month.geojson"
    #adds a User-Agent header so the request is less likely to be blocked
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

    #tries opening the url and reading the JSON data
    try:
        with urllib.request.urlopen(req) as handle:
            data = handle.read()
    except Exception as err:
        print("Error opening URL:", err)
        return

    #converts the JSON data into a Python dictionary
    eData = json.loads(data)

    #builds the dictionary and then the list of sig values
    sigDict = buildSigDict(eData)
    sigList = makeSigListFromDict(sigDict)

    #calculates the stats using built-in functions and the statistics module
    minSig = min(sigList)
    maxSig = max(sigList)
    meanSig = statistics.mean(sigList)
    medianSig = statistics.median(sigList)
    stdevSig = statistics.stdev(sigList)
    modesSig = statistics.multimode(sigList)

    #prints each stat formatted to 3 decimal places
    print("The minimum sig is {0:.3f}".format(minSig))
    print("The maximum sig is {0:.3f}".format(maxSig))
    print("The mean sig is {0:.3f}".format(meanSig))
    print("The median sig is {0:.3f}".format(medianSig))
    print("The standard deviation of sig is {0:.3f}".format(stdevSig))

    #formats all modes to 3 decimal places in case there is more than one
    formattedModes = ", ".join("{0:.3f}".format(m) for m in modesSig)
    print("The mode(s) of sig is/are {0}".format(formattedModes))

#executes the command
main()