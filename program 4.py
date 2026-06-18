choice = int(input("Enter Choice:\n1. Min to Max\n2. Max to Min\n"))

arr = [45, 15, 35, 5, 25]

match choice:
    case 1:
        arr.sort()
        print("Ascending Order:", arr)

    case 2:
        arr.sort(reverse=True)
        print("Descending Order:", arr)

    case _:
        print("Invalid Choice")