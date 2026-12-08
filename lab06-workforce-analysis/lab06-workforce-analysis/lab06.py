import csv
from operator import itemgetter

INDUSTRIES = ['Agriculture', 'Business services', 'Construction', 'Leisure/hospitality', 'Manufacturing']

def read_file(fp):
    """Docstring"""
    reader = csv.reader(fp)
    next(reader, None)
    next(reader, None)
    next(reader, None)
    next(reader, None)
    master_list = []
    for line in reader:
        if not line or not any(line):
            continue
        col1=line[1].replace(',', "").strip()
        if col1 =="" or(not col1[0].isdigit() and col1[0] != "<"):
            continue
        master_list.append(line)
    print(master_list)
    return master_list

def get_totals(master_list):
    """Docstring"""
    us_pop= 0
    total_pop = 0
    for line in master_list:
        if line[0].strip() == "U.S.":
            line[1] = int(line[1].replace(',', "").strip())
            us_pop += line[1]

    for i in master_list:
        for line in range(6,57):
            i[line] = int(i[line].replace(',', "").replace("%","").strip())
            total_pop += line[i]
            next(reader, None)


    #new_list = sorted(master_list, key=itemgetter(0))
    #new_list = sorted(new_list, key=itemgetter(1), reverse=True)
    return us_pop, total_pop  # temporary return value so main runs


def get_largest_states(master_list):
    """Docstring"""
    return None  # temporary return value so main runs


def get_industry_counts(master_list):
    """Docstring"""
    return None  # temporary return value so main runs






def main():
    fp = open("energy_workforce.csv")
    L = read_file(fp)

    us_pop, total_pop = get_totals(L)
    if us_pop and total_pop:
        # if their values are not None
        print("\nData on Renewable Energy Workforce\n")
        print("Summative:", us_pop)
        print("Total    :", total_pop)

    states = get_largest_states(L)
    if states:  # if their value is not None
        print("\nStates with Above-National Renewable Energy Workforce Percentage")
        for state in states:
            state = state.replace('\n', ' ')
            print(state)

    counters = get_industry_counts(L)
    if counters:  # if their value is not None
        print("\nIndustries with Largest Renewable Energy Workforce by State")
        print("{:24s} {:10s}".format("industry", "count"))
        for tup in counters:
            print("{:24s} {:2d}".format(tup[0], tup[1]))


if __name__ == "__main__":
    main()

