from operator import itemgetter

def build_outer_map(in_file, data_map):
    """
    Reads a file containing pairs of continent and country,
    and updates a map (dictionary) with continent-country relationships.
    The dictionary is of the form {continent: {country: []}}

    Parameters:
        in_file (file object): A file object where each line contains
                               a continent followed by a country, separated by a space.
        data_map (dict): A dictionary that stores continent as keys and
                         corresponding countries as nested dictionaries.
    """

    in_file.readline()  # skip the header line

    # REPLACE WITH YOUR CODE: READ EACH LINE FROM FILE 1
    for line in in_file:

        # Split the line into two words (based on whitespace)
        continent_list = line.strip().split()

        # Convert to Title case, discard whitespace
        continent = continent_list[0].strip().title()
        country = continent_list[1].strip().title()

        # Ignore empty strings for continent and countries
        if continent and country:
            # If current continent not in map, insert it in the dictionary
            # with a value {}
            # REPLACE WITH YOUR CODE

            # If country not in map[continent], insert it in the dictionary with a value []
            # (continent is guaranteed to be in map)

            if continent not in data_map:
                data_map[continent] = {}

            if country not in data_map[continent]:
                data_map[continent][country] = []

    # Close file
    in_file.close()


def build_inner_map(in_file, data_map):
    """
    Reads a file containing pairs of country and city,
    and updates a map (dictionary) that relates continents to countries and cities.
    The dictionary is of the form {continent:{country:[cities]}}

    Parameters:
        in_file (file object): A file object where each line contains
                               a country followed by a city, separated by spaces.
        Data_map (dict): A dictionary where continents are keys, and for each continent,
                         countries are keys, with the values being lists of cities.
    """

    in_file.readline()  # skip the header line

    # REPLACE WITH YOUR CODE: READ EACH LINE FROM FILE 2
    for line in in_file:

        # Split the line into two words (based on whitespace)
        countries_list = line.strip().split()

        # Convert to Title case, discard whitespace
        country = countries_list[0].strip().title()
        city = countries_list[1].strip().title()

        # Ignore empty strings for country and city
        if country and city:
            # for each continent in the map, find the country
            for continent in data_map:
                # insert city only if country in map
                if country in data_map[continent]:
                    # if city is not in the list of cities for the country,
                    # add it to the list

                    if city not in data_map[continent][country]:
                        data_map[continent][country].append(city)


    # Close file
    in_file.close()



# Uncomment this function after you are done with the all the build_map functions
def display_map(data_map):
    """
    Displays the continent-country-city map in a structured format.

    Parameters:
        Data_map (dict): A dictionary where the keys are continents,
                        and the values are dictionaries where the keys
                        are countries and the values are lists of cities.
    """
    # This is the algorithm for this function
    # create a sorted list of the continent keys
    # For each continent in the sorted list
    #     print(f"{continent}:")
    #     create a sorted list of the countries keys in the continents
    #     For each country in country list
    #         print(f"{country:>10s} --> ",end = '') #country in countries_list
    #         create a sorted list of the cities
    #         join all cities in the list into a string separated by commas and spaces
    #         hint: use join() function
    #         print the created string of cities
    continents = sorted(data_map.keys())

    for continent in continents:
        print(f"{continent}:")
        countries = sorted(data_map[continent].keys())

        for country in countries:
            print(f"{country:>10s} --> ", end='')

            cities = sorted(data_map[continent][country])
            city_string = ", ".join(cities)

            print(city_string)


def open_file(prompt_str):
    while True:
        try:
            filename = input(prompt_str)
            print()

            in_file = open(filename, "r")
            return in_file

        except IOError:
            print("\n*** unable to open file ***\n")
            in_file = None


def main():
    in_file1 = open_file(":~Enter file name ~:")  # Continents with countries file: continents.txt
    in_file2 = open_file("\n:~Enter file name ~:")  # Countries with cities file: cities.txt

    data_map = {}  # empty dictionary
    build_outer_map(in_file1, data_map)  # data_map is a dictionary
    build_inner_map(in_file2, data_map)  # data_map is a dictionary
    display_map(data_map)  # uncomment this line after you are done with build_map function



if __name__ == "__main__":
    main()
