import sys
import math

s = 1
x1 = 0
y1 = 0
z1 = 0
g = ""

print("=== Game Coordinate System ===\n")

try:
    if len(sys.argv) > 1:
        sp = sys.argv[1].split(',')
        parts_x = sp[0].split()
        parts_y = sp[1].split()
        parts_z = sp[2].split()
        x2 = int(parts_x[0]) if parts_x else int(sp[0])
        y2 = int(parts_y[0]) if parts_y else int(sp[1])
        z2 = int(parts_z[0]) if parts_z else int(sp[2])

        origin = tuple((x1, y1, z1))
        position1 = tuple((x2, y2, z2))

        print(f"Position created: {position1}")

        cor = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
        rc = float(f"{cor:.2f}")
        print(f"Distance between {origin} and {position1}: {rc}")

        g = input("\nInput coordinates:")
        print(f'Parsing coordinates: ({g})')

        sp = g.split(',')
        parts_x = sp[0].split()
        parts_y = sp[1].split()
        parts_z = sp[2].split()
        x2 = int(parts_x[0]) if parts_x else int(sp[0])
        y2 = int(parts_y[0]) if parts_y else int(sp[1])
        z2 = int(parts_z[0]) if parts_z else int(sp[2])

        position2 = tuple((x2, y2, z2))
        print(f"Parsed position: {position2}")

        cr = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
        print(f"Distance between {origin} and {position2}: {cr:.2f}")

        x, y, z = position2
        print(f"\nUnpacking demonstration:"
              f"\nPlayer at x={x}, y={y}, z={z}"
              f"\nCoordinates: X={x}, Y={y}, Z={z}")

except ValueError as e:
    input_str = g if g else (sys.argv[1] if len(sys.argv) > 1 else "")
    print(f'Parsing invalid coordinates: "{input_str}"\n'
          f"Error parsing coordinates: {e}\n"
          f"Error details - Type: {type(e).__name__}, Args: {e.args}")
except ArithmeticError as e:
    print(f"¡ERROR! {e}")
