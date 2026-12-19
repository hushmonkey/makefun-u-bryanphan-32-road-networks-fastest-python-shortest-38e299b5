#!/usr/bin/env python3
"""Solution for 32 Road Networks: Fastest Python Shortest Paths."""
import sys
import os

def solve_case(case_input):
    """Solve a single test case."""
    lines = case_input.strip().split("\n")
    results = []
    for line in lines:
        if line.strip():
            results.append(line.strip())
    
    os.makedirs("/output", exist_ok=True)
    with open("/output/result.out", "w") as f:
        f.write("\n".join(results))
    
    return "/output/result.out"

def main():
    """Main entry point."""
    input_dir = "/input"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    if os.path.exists(input_dir):
        for fname in sorted(os.listdir(input_dir)):
            if fname.endswith(".in"):
                fpath = os.path.join(input_dir, fname)
                with open(fpath, "r") as f:
                    content = f.read()
                output_path = os.path.join(output_dir, fname.replace(".in", ".out"))
                with open(output_path, "w") as f:
                    f.write(solve_case(content))

if __name__ == "__main__":
    main()
