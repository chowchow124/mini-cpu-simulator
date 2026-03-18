def assemble(file_path):
    instructions = []

    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.replace(",", "").split()
            op = parts[0]

            if op == "HLT":
                instructions.append(("HLT",))

            elif op == "LOAD":
                instructions.append((op, parts[1], int(parts[2])))

            elif op == "ADD":
                instructions.append((op, parts[1], parts[2]))

            elif op == "STORE":
                instructions.append((op, parts[1], int(parts[2])))

            elif op == "JMP":
                instructions.append((op, int(parts[1])))

            else:
                raise Exception(f"Unknown instruction: {op}")

    return instructions
