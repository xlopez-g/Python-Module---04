#!/usr/bin/env python3

import sys
import typing


def stream_manage() -> None:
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
            print("[STDERR] Error opening file"
                  f" '{sys.argv[1]}':", e, file=sys.stderr)
            print("", file=sys.stderr)
            return
        except PermissionError as e:
            print("[STDERR] Error opening file"
                  f" '{filetoread}':", e, file=sys.stderr)
            print("", file=sys.stderr)
            return

        lines = archive.split("\n")
        new_archive = ""
        for i in range(0, len(lines)):
            line = lines[i]
            if line != "":
                line = line + "#" + "\n"
                new_archive += line
            else:
                if i != len(lines) - 1:
                    new_archive += "\n"

        print("---\n")
        print(new_archive, end="")
        print("---")

        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()

        new_name = sys.stdin.readline()

        name_parse = new_name.split("\n")

        new_name = name_parse[0]
        if new_name == "":
            print("Not saving data.")
            return
        else:
            print(f"Saving data to '{new_name}'")
            try:
                io = open(new_name, "w")
                io.write(new_archive)
                io.close()
                print(f"Data saved in file '{new_name}'")
            except PermissionError as e:
                print("[STDERR] Error opening file"
                      f" '{new_name}':", e, file=sys.stderr)
                print("Data not saved.", file=sys.stderr)
                return


if __name__ == "__main__":
    stream_manage()
