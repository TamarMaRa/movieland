from itertools import count


def create():
    t = []
    print("Welcome to Movieland!")
    line = int(input("Enter the number of rows in the theater: "))

    for row in range(line):
        rows = []
        chairs = int(input("Enter the number of columns in the theater:"))
        for col in range(chairs):
            if col == 0:
                rows.append(row + 1)
            rows.append("_")
        t.append(rows)
    return t


def print_theater(t):
    print("Here are the places in the theater:")
    for row in range(len(t)):
        for col in range(len(t[row])):
            print(t[row][col], end=" ")
        print()


def pick_spots():
    costumer_tickets = []
    ticket_num = int(input("How many tickets would you like? enter 0 to exit:"))
    name = input("Enter invitor name: ")
    name_list = [name]
    for ticket in range(ticket_num):
        print("Where would you like to sit?")
        line = int(input("Enter the row number: "))
        chair = int(input("Enter the column number: "))
        spot = [line, chair]
        costumer_tickets.append(spot)
    return costumer_tickets, name_list


def change_sits():
    while True:
        print("Where would you like to sit?")
        line = int(input("Enter the row number: "))
        chair = int(input("Enter the column number: "))
        spot = [line, chair]
        if check_validity(theater, spot):
            return spot


def check_validity(t, c_list):
    # TODO: fix validity check
    for spot in range(len(c_list) - 1):
        if len(c_list) != 2:
            if c_list[spot][0] > t[c_list[spot][0] + 1] or c_list[spot][1] > len(t[c_list[spot][0]]):
                print("This place doesn't exist in this theater.\n" + "try again")
                c_list[spot] = change_sits()
                check_validity(t, c_list)

            elif c_list[spot][0] != c_list[spot + 1][0]:
                print("Not all tickets are in the same row.\n" + "try again")
                c_list[spot] = change_sits()
                check_validity(t, c_list)

            elif c_list[spot] != c_list[spot + 1] - 1:
                print("Not all tickets are linked.\n" + "try again")
                c_list[spot] = change_sits()
                check_validity(t, c_list)

            elif check_availability(t, c_list):
                print("Place is already taken.\n" + "try again")
                c_list[spot] = change_sits()
                check_validity(t, c_list)

        else:
            if c_list[spot][0] > t[c_list[spot][0] + 1] or c_list[spot][1] > len(t[c_list[spot][0]]):
                print("This place doesn't exist in this theater.\n" + "try again")
                c_list[spot] = change_sits()
                check_validity(t, c_list)

    return True


def check_availability(t, c_list):
    line = int(c_list[0][0][0])
    start_chair = int(c_list[0][0][1])
    end_chair = int(c_list[0][len(c_list[0]) - 1][1])

    for chair in range(start_chair, end_chair):
        if t[line - 1][chair - 1] != "_":
            return False
    return True


def insert(t, c_list):
    if check_availability(t, c_list):
        for row in range(len(c_list) - 1):
            for col in range(len(c_list[row])):
                t[row][col + 1] = "name"  # place holder
    return t


if __name__ == '__main__':
    theater = create()

    print("Ready fo invitations!")
    print_theater(theater)
    c_tickets = pick_spots()
    # valid = check_validity(theater,c_tickets)
    print_theater(insert(theater, c_tickets))
