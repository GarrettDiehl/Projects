  ################################################################################
#
# Computer Project 05
# This program reads weather data from CSV files for multiple cities.
# The user enters city names and the program loads the corresponding data files.
# The data includes temperatures, precipitation, snow, and snow depth.
# The program stores the weather data in lists for each city.
# A menu allows the user to choose different weather statistics to view.
# The user can find the highest value for a category across cities.
# The user can also find the lowest value or average value for a category.
# The program can calculate the most common values (modes) for weather data.
# A summary option shows min, max, average, and modes for one city.
# The program continues running until the user chooses to quit.
#
################################################################################



import csv
from datetime import datetime
from operator import itemgetter


TOL = 0.02
CATEGORIES = ["date",  "average temp", "high temp", "low temp", "precipitation",
           "snow", "snow depth"]

BANNER = 'This program will take in csv files with weather data and compare \
the sets.\nThe data is available for high, low, and average temperatures,\
\nprecipitation, and snow and snow depth.'

MENU = (
    "\nMenu Options:\n"
    "  1. Highest value for a specific category for all cities\n"
    "  2. Lowest value for a specific category for all cities\n"
    "  3. Average value for a specific category for all cities\n"
    "  4. Modes for a specific category for all cities\n"
    "  5. Summary Statistics for a specific category for a specific city\n"
    "  H. Show menu\n"
    "  Q. Quit"
)


def check_date(start_str, end_str, date_str):
    """
    Given helper function: this function check if a date is within a range
    Parameters:
        start_str, end_str: is a string of the start and end date in
                            mm/dd/yyyy format, i.e., 03/01/2000
        date_str: is a string of the date to check in mm/dd/yyyy format
    Returns:
        Boolean
    """
    start_date = datetime.strptime(start_str, "%m/%d/%Y").date()
    end_date = datetime.strptime(end_str, "%m/%d/%Y").date()
    date = datetime.strptime(date_str, "%m/%d/%Y").date()

    if start_date <=date<=end_date:
        return True
    else:
        return False

def open_files():
    """ Docstring"""
    cityinput = input("\n:~Enter cities names ~:")
    citylist = cityinput.split(",")
    cities =[]
    filepointers =[]
    for city in citylist:
        city = city.strip()
        filename = city + ".csv"
        try:
            fp =open(filename, "r")
            cities.append(city)
            filepointers.append(fp)
        except FileNotFoundError:
            print(f"\nError: File {filename} not found.")
    return cities, filepointers

def read_files(cities_fp):
    """ Docstring"""
    masterlist = []

    for fp in cities_fp:
        citydata = []
        reader = csv.reader(fp)
        next(reader)
        next(reader)
        for row in reader:
            date = row[0]
            values = []
            for i in row[1:]:
                if i == "":
                    values.append(None)
                else:
                    values.append(float(i))
            record = (date, values[0], values[1], values[2], values[3], values[4], values[5])
            citydata.append(record)
        masterlist.append(citydata)
        fp.close()
    return masterlist
# define your other helper functions here

def daterange():
    """ Prompts the user for a starting and ending date and converts them into datetime objects while checking for valid date format."""
    start = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start_date = datetime.strptime(start, "%m/%d/%Y")
        end_date = datetime.strptime(end, "%m/%d/%Y")
        return start_date, end_date

    except ValueError:
        print("Error: invalid date format")
        return None, None

def highestoption(masterlist,cities):
    """Prompts the user for a starting and ending date and converts them into datetime objects while checking for valid date format."""
    start_date = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end_date = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start = datetime.strptime(start_date, "%m/%d/%Y")
        end = datetime.strptime(end_date, "%m/%d/%Y")
    except ValueError:
        print("Error: invalid date format")
        return

    while True:
        category = input("\n:~Enter desired category ~:").lower()
        category = category.lower()
        index = categoryindex(category)
        if index != -1:
            break
        print(f"{category} category is not found.")

    print(f"\n{category}:")
    for cityname in sorted(cities):
        city_index = cities.index(cityname)
        citydata = masterlist[city_index]

        values = valuesfunction(citydata, start, end, index)
        if values:
            prints("Max",cityname, max(values))

def lowestoption(masterlist,cities):
    """Finds and prints the lowest value for a selected weather category within a specified date range for each city."""
    start_date = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end_date = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start = datetime.strptime(start_date, "%m/%d/%Y")
        end = datetime.strptime(end_date, "%m/%d/%Y")
    except ValueError:
        print("Error: invalid date format")
        return
    while True:
        category = input("\n:~Enter desired category ~:").lower()
        index = categoryindex(category)
        if index != -1:
            break
        print(f"{category} category is not found.")
        return
    print(f"\n{category}:")
    for cityname in sorted(cities):
        city_index = cities.index(cityname)
        citydata = masterlist[city_index]

        values = valuesfunction(citydata, start, end, index)
        if values:
            prints("Min",cityname,min(values))

def average(masterlist,cities):
    """Finds and prints the lowest value for a selected weather category within a specified date range for each city."""
    start_date = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end_date = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start = datetime.strptime(start_date, "%m/%d/%Y")
        end = datetime.strptime(end_date, "%m/%d/%Y")
    except ValueError:
        print("Error: invalid date format")
        return
    while True:
        category = input("\n:~Enter desired category ~:").lower()
        index = categoryindex(category)
        if index != -1:
            break
        print(f"{category} category is not found.")

        print("Error: invalid category")
        return
    print(f"\n{category}:")
    for cityname in sorted(cities):
        city_index = cities.index(cityname)
        citydata = masterlist[city_index]

        values = valuesfunction(citydata, start, end, index)
        if values:
            avg = sum(values) / len(values)
            prints("Average", cityname, avg)

def modes(masterlist,cities):
    """Determines and prints the most frequently occurring values (modes) for a selected weather category within a specified date range for each city."""
    start_date = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end_date = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start = datetime.strptime(start_date, "%m/%d/%Y")
        end = datetime.strptime(end_date, "%m/%d/%Y")

    except ValueError:
        print("Error: invalid date format")
        return
    while True:
        category = input("\n:~Enter desired category ~:").lower()
        index = categoryindex(category)
        if index != -1:
            break
        print(f"{category} category is not found.")
    for cityname in sorted(cities):
        city_index = cities.index(cityname)
        citydata = masterlist[city_index]

        values = valuesfunction(citydata, start, end, index)

        if values:
            maxcount = 0
            modes =[]
            for i in values:
                count = values.count(i)
                if count > maxcount:
                    maxcount = count
                    modes =[i]
                elif count == maxcount and i not in modes:
                    modes.append(i)
            modes.sort()
            print(f"Modes for {cityname}: {modes}")

def summary(masterlist,cities):
    """Determines and prints the most frequently occurring values (modes) for a selected weather category within a specified date range for each city."""
    cityname = input("\n:~ Enter a city name ~:")
    if cityname not in cities:
        print("Error: invalid city name")
        return

    city_index = cities.index(cityname)
    citydata = masterlist[city_index]
    start_date = input("\n:~Enter a starting date (in mm/dd/yyyy format) ~:")
    end_date = input("\n:~Enter an ending date (in mm/dd/yyyy format) ~:")
    try:
        start = datetime.strptime(start_date, "%m/%d/%Y")
        end = datetime.strptime(end_date, "%m/%d/%Y")
    except ValueError:
        print("Error: invalid date format")
        return
    while True:
        category = input("\n:~Enter desired category ~:").lower()
        index = categoryindex(category)
        if index != -1:
            break
        print(f"{category} category is not found.")

    values = valuesfunction(citydata, start, end, index)
    if not values:
        print("No data found")
        return
    minimum = min(values)
    maximum = max(values)
    average = averagecalc(values)

    modes = modecalc(values)

    print(f"Min: {minimum:.2f}")
    print(f"Max: {maximum:.2f}")
    print(f"Avg: {average:.2f}")
    print(f"Modes: {modes}")

def categoryindex(category):
    """Determines the index position of a weather category in the data records so the correct value can be accessed."""
    if category == "average temp":
        return  1
    elif category == "high temp":
        return  2
    elif category == "low temp":
        return  3
    elif category == "precipitation":
        return  4
    elif category == "snow":
        return  5
    elif category == "snow depth":
        return 6
    else:
        return -1

def valuesfunction(citydata,start,end,index):
    """Collects and returns all valid data values for a specific category within a given date range for a city."""
    values =[]
    for record in citydata:
        record_date = datetime.strptime(record[0], "%m/%d/%Y")
        if start <= record_date <= end:
            value = record[index]
            if value is not None:
                values.append(value)
    return values

def averagecalc(values):
    """Collects and returns all valid data values for a specific category within a given date range for a city."""
    return sum(values) / len(values)

def modecalc(values):
    """Calculates and returns the average of a list of numeric values."""
    max_count = 0
    modes = []
    for i in values:
        count = values.count(i)

        if count > max_count:
            max_count = count
            modes = [i]
        elif count == max_count and i not in modes:
            modes.append(i)
    modes.sort()
    return modes
def prints(label,city,value):
    """Prints a city name and its associated result value in a consistent format."""
    print(f"{label} for {city}: {value:.2f}")
def main():
    print(BANNER)
    cities, cities_fp = open_files()
    masterlist = read_files(cities_fp)
    print(MENU)
    while True:
        choice = input("\n:~ Enter Menu Choice ~:")
        if choice == "Q":
            print("\nThank you using this program!")
            break
        elif choice == "H":
            print(MENU)
        elif choice =="1":
            highestoption(masterlist, cities)
        elif choice == "2":
            lowestoption(masterlist, cities)
        elif choice == "3":
            average(masterlist, cities)
        elif choice == "4":
            modes(masterlist, cities)
        elif choice == "5":
            summary(masterlist, cities)
        elif choice not in ("1","2","3","4","5","H"):
            print("Error: enter a valid option")
            print(MENU)



if __name__ == "__main__":
    main()

