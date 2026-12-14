import os

WALL_TABLE = bytes(48 if byte == 35 else 49 for byte in range(256))


def solve(text):
    answers = []
    pos = 0
    line_end = text.index(b"\n", pos)
    count = int(text[pos:line_end])
    pos = line_end + 1
    for _ in range(count):
        line_end = text.index(b"\n", pos)
        space = text.index(b" ", pos)
        rows = int(text[pos:space])
        cols = int(text[space + 1:line_end])
        pos = line_end + 1
        end = pos + rows * (cols + 1)
        block = text[pos:end]
        pos = end
        width = cols + 2
        grid = block.split(b"\n")
        if len(grid) > rows:
            del grid[rows:]
        padded = b"".join(b"0" + row.translate(WALL_TABLE) + b"0" for row in grid)
        openmask = int(padded, 2)
        flat = b"".join(grid)
        size = len(padded)

        def cell_mask(index):
            r, c = divmod(index, cols)
            return 1 << (size - 1 - (r * width + c + 1))

        start = cell_mask(flat.index(b"S"))
        exit_ = cell_mask(flat.index(b"E"))
        if start == exit_:
            answers.append(0)
            continue
        from_start = openmask ^ start
        from_exit = openmask ^ exit_
        wave_start = start
        wave_exit = exit_
        steps = 0
        while wave_start and wave_exit:
            steps += 1
            wave_start = ((wave_start << 1) | (wave_start >> 1) | (wave_start << width) | (wave_start >> width)) & from_start
            if wave_start & wave_exit:
                steps = steps * 2 - 1
                break
            from_start ^= wave_start
            wave_exit = ((wave_exit << 1) | (wave_exit >> 1) | (wave_exit << width) | (wave_exit >> width)) & from_exit
            if wave_exit & wave_start:
                steps = steps * 2
                break
            from_exit ^= wave_exit
        else:
            steps = -1
        answers.append(steps)
    return "\n".join(map(str, answers)) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(input_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as source:
            text = source.read()
        answer = solve(text)
        with open(os.path.join(output_dir, name[:-3] + ".out"), "w", newline="\n") as target:
            target.write(answer)


if __name__ == "__main__":
    main()
