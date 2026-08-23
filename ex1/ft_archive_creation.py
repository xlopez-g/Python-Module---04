#!/usr/bin/env python3

import sys
import typing


def archive_creation() -> None:
    if (len(sys.argv) != 2):
        print("Usage", sys.argv[0], "<file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        filetoread = sys.argv[1]
        try:
            io: typing.IO
            io = open(filetoread, "r")
            print("---\n")
            archive = io.read()
            print(archive, end="")
            print("---")
            io.close()
            print(f"File '{filetoread}' closed.")
        except FileNotFoundError as e:
            print(f"Error opening file '{sys.argv[1]}':", e)
            print("")
            return
        except PermissionError as e:
            print(f"Error opening file '{filetoread}':", e)
            print("")
            return

        lines = archive.split("\n")
        new_archive = ""
        i = 0
        for line in lines:
            if line != "":
                line = line + "#" + "\n"
                new_archive += line
            else:
                if i != len(lines) - 1:
                    new_archive += "\n"
            i += 1

        print("---\n")
        print(new_archive, end="")
        print("---")

        new_name = input("Enter new file name (or empty):")
        if new_name == "":
            print("Not saving data.")
            return
        else:
            io = open(new_name, "w")
            io.write(new_archive)
            print(f"Saving data to '{new_name}'")
            io.close()
            print(f"Data saved in file '{new_name}'")


if __name__ == "__main__":
    archive_creation()
