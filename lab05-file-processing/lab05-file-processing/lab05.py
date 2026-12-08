while True:
    filename =input(":~Input a file ~: ")
    try:
        fp = open(filename)
        break
    except FileNotFoundError:
        print("\nFile does not exist.")
    
fp.readline()
master_list = []
for line in fp:
    linr = line.spilt()
    #float line 1
    #float line 2
    for i in range(2,len(line)):
        line[i] = float(line[i])
    master_list.append(tuple(line))
print(master_list)
fp.close



"\n{:20s}{:>6s}{:>6s}{:>6s}{:>6s}{:>10s}"
"{:20s}{:6d}{:6d}{:6d}{:6d}{:10.2f}"
"{:20s}{:6.1f}{:6.1f}{:6.1f}{:6.1f}"


