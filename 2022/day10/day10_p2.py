def main():
    with open("day10/data.txt", "r") as f:
        contents = f.read()
    
    cycle = 0
    v = 1
    CRT = []
    def render(cycle, v):
        if cycle%40-1 in [v-1, v, v+1]:
            CRT.append('#')
        else:
            CRT.append('.')

    for line in contents.split('\n'):
        if line == 'noop':
            cycle += 1
            render(cycle, v)
        elif line.startswith('addx'):
            cycle += 1
            render(cycle, v)
            cycle += 1 
            render(cycle, v)
            v += int(line.split(' ')[-1])

    i, image, lines = 0, [], []
    while i < len(CRT):
        lines.append(CRT[i])
        if len(lines) == 40 or i == len(CRT):
            image.append(lines)
            lines = []
        i += 1
    
    for line in image:
        print(('').join(line))

if __name__ == "__main__":
    main()
