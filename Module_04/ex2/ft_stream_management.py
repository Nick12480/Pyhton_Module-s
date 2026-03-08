import sys 

def main():
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")

    id = input("Input Stream active. Enter archivist ID: ")
    status = input("Input Stream active. Enter status report: ")

    print(
        f"[STANDARD] Archive status from {id}: {status}",
        fils=sys.stdout
    )

    print(
        "[ALERT] System diagnostic: Communication channels verified",
        file=sys.stderr
    )
    
    print(
        "[STANDARD] Data transmission complete"
        "\n"
        "Three-channel communication test successful."
        )
    

if __name__ == "__main__":
    main()
