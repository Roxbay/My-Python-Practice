def main():
    print("=== Welcome to the Bruteforce Log Checker ===")
    logs_data()

def logs_data():
    logs = [
        "Success",
        "Success",
        "Success",
        "Success",
        "Failed",
        "Failed",
        "Failed"
    ]

    consecutive_fails = 0

    for event in logs:
        if event == "Success":
            consecutive_fails = 0

        elif event =="Failed":
            consecutive_fails += 1
        
        if consecutive_fails >= 3:
            print("The system has been hacked !!!")
            break
    
    else:
        print("The System is remain safe -_-")

    print("Scan Completed")
    print("The Checked Event:", len(logs))

main()