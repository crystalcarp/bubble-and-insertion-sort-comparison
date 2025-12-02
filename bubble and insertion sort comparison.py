import random, time

def bubblesort():
    items = [random.randint (0,100) for x in range (0,10000)]
    n = len(items)-1
    swapped = True
    start = time.time()
    while(swapped):
        swapped = False
        for x in range (0, n):
            for index in range(0, n):
                if (items[index] > items[index+1]):
                    temp = items[index]
                    items[index] = items[index+1]
                    items[index+1] = temp
    
                    swapped = True
        n = n - 1

    end = time.time()
    speed = round(end - start, 5)
    return (speed)

def insertionSort():
    items = [random.randint (0,100) for x in range (10000)]

    start = time.time()

    n = len(items)

    for index in range (1, n):
            current = items[index]
            index2 = index

            while (index2 > 0 and items[index2-1] > current):

                items[index2] = items[index2-1]
                index2 = index2 - 1

            items[index2] = current

    end = time.time()
    speed = round(end - start, 5)
    return (speed)

speed=bubblesort()
speed2=insertionSort()
print(f"time taken: {speed}")
print(f"Time taken: {speed2}")
