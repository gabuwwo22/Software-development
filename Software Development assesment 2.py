import statistics
import matplotlib.pyplot as plt

def checkPassword():
    correctPassword = "1234"
    password = input("Enter password: ")
    while password != correctPassword:
        password = input("Enter password: ")
    welcome()

def welcome():
    print("Welcome to Temperature Data Analytics")

def displayMenu():
    print("")
    print("\t(1) calculate mean")
    print("\t(2) calculate mode")
    print("\t(3) calculate median")
    print("\t(4) calculate standard deviation")
    print("\t(5) calculate data on a graph")
    print("")
    print("\t(6) Exit")
    print("")
    
    choice = int(input("Enter your choice: "))
    while ((choice < 0) or (choice > 5)):
        choice = int(input("Enter your choice: "))
        
    return choice
    

def processChoice(choice, tempList):
    
    if (choice == 1):
        getMean(tempList)
    elif (choice == 2):
        getMode(tempList)
    elif (choice == 3):
        getMedian(tempList) 
    elif (choice == 4):
        getStdDev(tempList)
    elif (choice == 5):
        plotData(tempList)
        

def getTempData():
    tempData = "23.6,25.4,NaN,25.8,26.2,32.3,"
    tempList = tempData.split(",")
    tempList.remove("NaN")
    tempList.remove("")
    dataNum = [float(x) for x in tempList]
    print(dataNum)
    
    return dataNum

def getYearData():
    yearData = "2021,2022,2023,2024,2025"
    dataNum = tempData.split(",")
    dataNum.remove("")
    return dataNum

def getMedian(tempList):
    median = statistics.mean(tempList)
    print(median)
    return

def getMean(tempList):
    mean = statistics.median(tempList)
    print(mean)
    return

def getMode(tempList):
    mode = statistics.mode(tempList)
    print(mode)
    return

def stdev(tempList):
    mode = statistics.stdev(tempList)
    print(median)
    return

def plotData(tempList):
    x=getYearData()
    y=getTempData()

    plt.plot(x,y)

    plt.xlabel('x-axis')
    plt.ylabel('y-axis')
    plt.title('simple line plot')


checkPassword()
choice = displayMenu()
tempList = getTempData()
processChoice(choice, tempList)

    