class CPU:
    def __init__(self):
        self.registers = {
            "R0": 0,
            "R1": 0,
            "R2": 0,
            "R3": 0
        }

        self.memory = [0] * 256
        self.pc = 0

    def run(self, instructions):
        while True:
            instr = instructions[self.pc]
            op = instr[0]

            print(f"PC={self.pc}, EXECUTING: {instr}")

            if op == "LOAD":
                reg = instr[1]
                value = instr[2]
                self.registers[reg] = value
                self.pc += 1

            elif op == "ADD":
                reg1 = instr[1]
                reg2 = instr[2]
                self.registers[reg1] += self.registers[reg2]
                self.pc += 1

            elif op == "STORE":
                reg = instr[1]
                addr = instr[2]
                self.memory[addr] = self.registers[reg]
                self.pc += 1

            elif op == "JMP":
                addr = instr[1]
                self.pc = addr

            elif op == "HLT":
                print("Program halted.")
                break

            else:
                raise Exception(f"Unknown instruction: {op}")
