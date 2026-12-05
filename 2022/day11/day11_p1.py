from collections import defaultdict

def main():
    with open("day11/data_ex.txt", "r") as f:
        contents = f.read()

    monkeys = defaultdict(lambda: {
            'starting_items': [],
            'operation': "",
            'operation_num': 0,
            'divisible': 0,
            'true': 0,
            'false': 0,
        })

    for section in contents.split('\n\n'):
        print(section)

if __name__ == "__main__":
    main()
