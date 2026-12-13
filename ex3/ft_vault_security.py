
def secure_archive(file_name, action="read", content="") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(file_name, 'r') as f:
                content = f.read()
            return (True, content)
        elif action == "write":
            with open(file_name, 'w') as f:
                f.write(content)
            return (True, "Content successfully written to file")
        return (False, "Invalid action")
    except OSError as e:
        return (False, str(e))


def ft_vault_security() -> None:
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(f"{secure_archive('/not/existing/file')}\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(f"{secure_archive('/etc/shadow')}\n")

    print("Using 'secure_archive' to read from a regular file:")
    print(f"{secure_archive('ancient_fragment.txt')}\n")

    success, content = secure_archive('ancient_fragment.txt')
    print("Using 'secure_archive' to write previous content to a new file:")
    if success:
        print(f"{secure_archive('new_fragment.txt', 'write', content)}\n")


if __name__ == "__main__":
    ft_vault_security()
