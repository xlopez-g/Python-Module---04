#!/usr/bin/env python3

import sys
import typing


def ancient_text() -> None:
    if (len(sys.argv) != 2):
        print("Usage", sys.argv[0], "<file>")
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        filetoread = sys.argv[1]
        try:
            io: typing.IO
            io = open(filetoread, "r")
            print("---\n")
            print(io.read(), end="")
            print("\n---")
            io.close()
            print(f"File '{filetoread}' closed.")
        except FileNotFoundError as e:
            print(f"Error opening file '{sys.argv[1]}':", e)
            print("")
        except PermissionError as e:
            print(f"Error opening file '{filetoread}':", e)
            print("")


if __name__ == "__main__":
    ancient_text()
