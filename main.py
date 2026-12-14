"""Career Advice from the GPS: one-line entry for make.fun.

The program writes exactly one line - a GPS recalculating so often it reads as career advice - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 95 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = "Sorry I'm late; my GPS said 'recalculating' so many times I started taking it as career advice."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
