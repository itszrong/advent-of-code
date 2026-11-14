def main():
    with open("day10/data.txt", "r") as f:
        contents = f.read()
    
    cycle = 0
    v = 1
    values = []

    for line in contents.split('\n'):
        if line == 'noop':
            cycle += 1
            if cycle == 20 or (cycle-20)%40 == 0:
                values.append(cycle*v)
        elif line.startswith('addx'):
            cycle += 1
            if cycle == 20 or (cycle-20)%40 == 0:
                values.append(cycle*v)
            cycle += 1 
            if cycle == 20 or (cycle-20)%40 == 0:
                values.append(cycle*v)
            v += int(line.split(' ')[-1])
    print(sum(values))
        


if __name__ == "__main__":
    main()
