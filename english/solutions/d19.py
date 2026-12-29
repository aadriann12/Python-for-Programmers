def count_lines(path_parts):
    with open(path_parts, encoding="utf-8") as file:
        return sum(1 for line in file if line.strip())
