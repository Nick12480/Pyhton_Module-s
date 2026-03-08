def read_file(file_name):
    try:
        print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
        with open(file_name) as f:
            print("SUCCESS:", f.read())
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    except Exception as e:
        print("Error:", e)


def main():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")

    read_file("lost_archiv.txt")
    print("STATUS: Crisis handled, system stable")

    read_file("classifeid_volt.txt")
    print("STATUS: Crisis handled, security maintained")

    read_file("standard_archiv.txt")
    print("STATUS: Normal operations resumed")

    print("All crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
