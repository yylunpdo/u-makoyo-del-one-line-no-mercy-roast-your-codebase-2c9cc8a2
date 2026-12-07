#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one roast line (max 180 characters) to /output/entry.txt
and prints the output path. Pure standard library.
"""
import os

LINE = "My side project has 47 TODOs, a function called do_stuff_final_v2 that nobody dares to delete, and a README that still claims it is 'blazing fast'."
# Verified: 147 characters, one sentence, UTF-8, within the 1-180 gate.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("/output/entry.txt")

if __name__ == "__main__":
    main()
