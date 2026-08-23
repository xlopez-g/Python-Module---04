#!/usr/bin/env python3


def secure_archive(file_name: str, numb: int = 1, to_write: str = "") -> tuple:
    true_false = False
    result = ""
    try:
        if numb == 1:
            with open(file_name, "r") as file:
                true_false = True
                result = file.read()
        elif numb == 2:
            with open(file_name, "a") as file:
                file.write(to_write)
                return (True, 'Content successfully written to file')
    except FileNotFoundError as e:
        result = str(e)
    except PermissionError as e:
        result = str(e)

    result_tuple = (true_false, result)
    return (result_tuple)


def vault_security() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    res = secure_archive('/not/existing/file', 1, "hello")
    print(res)
    print("")
    print("Using 'secure_archive' to read from an inaccessible file:")
    res = secure_archive("/etc/shadow")
    print(res)
    print("")
    print("Using 'secure_archive' to read from a regular file:")
    res = secure_archive("ancient_fragment.txt", 1, "hello")
    print(res)
    print("")
    print("Using 'secure_archive' to write previous content to a new file:")
    res = secure_archive("ancient_fragment.txt", 2, "hello")
    print(res)


if __name__ == "__main__":
    vault_security()
