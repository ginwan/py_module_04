import sys
import typing


def ft_archive_creation() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    file_name = sys.argv[1]
    try:
        print(f"Accessing file '{file_name}'")
        file: typing.IO = open(file_name, 'r')
        file_content = file.read()
        print("---\n")
        print(f"{file_content}")
        print("\n---")
        file.close()
        print(f"File '{file_name}' close.\n")

        print("Transform data:")
        lines = file_content.splitlines()
        new_content = ""
        print("---\n")
        for line in lines:
            new_content += line + "#\n"
        print(f"{new_content}")
        print("\n---")

        new_file = input("Enter new file name (or empty):")
        if new_file != "":
            print(f"Saving data to '{new_file}'")
            new_file_content = open(new_file, 'w')
            new_file_content.write(new_content)
            print(f"Data saved in file '{new_file}'")
            new_file_content.close()
        else:
            print("Not saving data.")

    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")


if __name__ == "__main__":
    ft_archive_creation()
