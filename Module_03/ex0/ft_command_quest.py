import sys


def ft_command_quest():
    i = len(sys.argv)
    s = 0
    print("=== Command Quest ===")
    print(f"Program name:, {sys.argv[0]}")
    if i > 1:
        print("Arguments received:", i-1)
    else:
        print("No arguments provided")
    for s in range(i):
        print(f"Argument {s}: {sys.argv[s]}")
    print("Total arguments:", i)
