import sys


def ft_ancient_text():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    file_name = sys.argv[1]
    try:
        print(f"Accessing file '{file_name}'")
        file = open(file_name, 'r')
        file_content = file.read()
        print("---\n")
        print(f"{file_content}")
        print("---")
        file.close()
        print(f"File '{file_name}' close.")
    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")


if __name__ == "__main__":
    ft_ancient_text()
