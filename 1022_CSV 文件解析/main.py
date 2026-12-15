import sys

lines = []
for line in sys.stdin:
    line = line.rstrip("\n")
    lines.append(line.replace(",","\t"))
for line in lines:
    print(line + '\t')
