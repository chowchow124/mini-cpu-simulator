from cpu import CPU
from assembler import assemble

program = assemble("programs/demo.asm")

cpu = CPU()
cpu.run(program)

print("\nFinal Registers:", cpu.registers)
print("Memory (first 10):", cpu.memory[:10])
