import statistics
   
def stdDev(data):
    data = statistics.pstdev(data)
    print(data)
    return
    
data = [1, 3, 5, 7, 9, 11]
stdDev(data)