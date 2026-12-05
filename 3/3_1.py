input = open('input.txt').read()
lines = input.split('\n')

squares = 0
for line_idx, line in enumerate(lines):
    for c_idx, c in enumerate(line):
        if c == '#':
            for c_idx_2, c_2 in enumerate(line[(c_idx+1):]):
                if c_2 == '#':
                    side = c_idx_2 + 1
                    if (line_idx + side) < len(lines):
                        if (lines[line_idx + side][c_idx] == '#') and (lines[line_idx + side][c_idx_2 + c_idx + 1] == '#'):
                            squares += 1
                            
print(squares)
                 
            