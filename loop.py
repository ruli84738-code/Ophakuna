import os
import signal
import time
import subprocess


# Join :- @HAKUNA_OWNER # Set the path to the script you want to restart
script_to_restart = "new.py"

def restart_script():
    # Join :- @HAKUNA_OWNER # Run the script
    print("HAKUNA SERVER START HO GAYA MAA CHOD DO AB BGMI KI ")
    process = subprocess.Popen(["python3", script_to_restart], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return process

def main():
    process = restart_script()
    while True:
        time.sleep(480)  # Join :- @HAKUNA_OWNER # Sleep for 30 seconds
        # Join :- @HAKUNA_OWNER # Send Ctrl+C signal to the process
        process.send_signal(signal.SIGINT)
        # Join :- @HAKUNA_OWNER # Wait for the process to terminate
        process.wait()
        # Join :- @HAKUNA_OWNER # Restart the script
        process = restart_script()

if __name__ == "__main__":
    main()