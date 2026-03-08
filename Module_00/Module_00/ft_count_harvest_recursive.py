def ft_count_harvest_recursive():
    c = int(input("Days until harvist: "))
    count = c
    while c != 0:
        print("Day", c - 1)
        count = count - 1
    # for f in range(c,0,-1):
    #     print("Day",f)
    print("Harvest time!")

ft_count_harvest_recursive()