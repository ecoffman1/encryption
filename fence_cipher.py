def find_depth(number,depth):
    increment = 1
    height = 0
    for i in range(number):
        height += increment
        if height == depth-1 or height == 0:
            increment *= -1
    return height

def encode(string,depth):
    parts = []
    for i in range(depth):
        parts.append("")

    for index,char in enumerate(string):
        current_depth = find_depth(index,depth)
        parts[current_depth] += char

    whole = ""
    for string in parts:
        whole += string
    
    return whole

def decode(string, depth):
    rows = []
    for i in range(depth):
        rows.append([""])
    
    array = []
    for i in range(len(string)):
        column = []
        for i in range(depth):
            column.append("")
        array.append(column)
    
    index = 0
    for i in range(depth):
        for j in range(len(string)):
            if find_depth(j,depth) == i:
                array[j][i] = string[index]
                index += 1

    decoded_string = ""
    for i in range(len(string)):
        current_depth = find_depth(i,depth)
        decoded_string += array[i][current_depth]

    return decoded_string

running = True
while running:
    print('''1. Encode\n2. Decode\n3. Brute Force Decode\n4. Quit\n''')

    option = input("Please Choose an Option >> ")
    if option != "4":
        string = input("\nPlease input a desired string >> ")
    depth = 1
    if(option == "1" or option == "2"):
        depth = int(input("Please input desired depth >> "))

    if option == "1":
        print(f"Encoded String: {encode(string,depth)}")
    elif option == "2":
        print(f"Decoded String: {decode(string,depth)}")
    elif option == "3":
        for i in range(2,len(string)):
            print(f"Decoded at Depth {i}: {decode(string,i)}")
    elif option == "4":
        running = False
    else:
        print("Not a valid option, restarting")