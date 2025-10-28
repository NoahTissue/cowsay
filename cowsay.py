import sys
from heifer_generator import get_cows

def list_cows(cows):
    names = []
    for cow in cows:
        names.append(cow.name)
    print(f"Cows available: {' '.join(names)}")




def find_cow(name, cows):
    for cow in cows:
        if cow.get_name() == name:
            return cow

    return None



def main():
    cows = get_cows()
    args = sys.argv

    if len(args) == 2 and args[1] == '-l':
        list_cows(cows)
    elif args[1] == '-n':
        cow_name = args[2]
        message  = ' '.join(args[3:])
        cow = find_cow(cow_name, cows)

        if cow:
            print(message)
            print(cow.get_image())
        else:
            print(f"Could not find {cow_name} cow!")
    elif len(args) >= 2:
        default_cow = cows[0]
        message = ' '.join(args[1:])
        print(message)
        print(default_cow.get_image())




if __name__ == '__main__':
    main()





