files = ["1.txt", "2.txt"]

file_data = []

for file in files:
    with open(file, encoding="utf-8") as f:
        lines = f.readlines()
        file_data.append((len(lines), file, lines))

file_data.sort()

with open("result.txt", "w", encoding="utf-8") as result:
    for line_count, filename, lines in file_data:
        result.write(f"{filename}\n")
        result.write(f"{line_count}\n")
        result.writelines(lines)