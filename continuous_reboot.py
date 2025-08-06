#!/usr/bin/env python3
"""
Continuous Ubuntu Reboot Script
WARNING: This script will continuously reboot your system!
Use with extreme caution and only in controlled environments.
"""

import os
import sys
import time
import datetime
import subprocess
import signal
from pathlib import Path

# Configuration
LOG_FILE = "/var/log/continuous_reboot.log"
COUNTER_FILE = "/var/log/reboot_counter.txt"
DELAY_SECONDS = 30  # Wait time before reboot

class ContinuousRebooter:
    def __init__(self):
        self.counter = self.load_counter()
        self.setup_signal_handlers()
        
    def setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle interrupt signals"""
        print(f"\nReceived signal {signum}. Stopping reboot cycle...")
        self.log_message("Reboot cycle interrupted by signal")
        sys.exit(0)
    
    def load_counter(self):
        """Load the reboot counter from file"""
        try:
            if os.path.exists(COUNTER_FILE):
                with open(COUNTER_FILE, 'r') as f:
                    return int(f.read().strip())
            return 0
        except (ValueError, IOError):
            return 0
    
    def save_counter(self):
        """Save the current counter to file"""
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(COUNTER_FILE), exist_ok=True)
            with open(COUNTER_FILE, 'w') as f:
                f.write(str(self.counter))
        except IOError as e:
            print(f"Warning: Could not save counter: {e}")
    
    def log_message(self, message):
        """Log message to both console and file"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] Reboot #{self.counter}: {message}"
        
        # Print to console
        print(log_entry)
        
        # Write to log file
        try:
            os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
            with open(LOG_FILE, 'a') as f:
                f.write(log_entry + '\n')
                f.flush()  # Ensure it's written before reboot
        except IOError as e:
            print(f"Warning: Could not write to log file: {e}")
    
    def check_privileges(self):
        """Check if running with sufficient privileges to reboot"""
        if os.geteuid() != 0:
            print("ERROR: This script requires root privileges to reboot the system.")
            print("Please run with sudo: sudo python3 continuous_reboot.py")
            return False
        return True
    
    def confirm_action(self):
        """Get user confirmation before starting"""
        print("=" * 60)
        print("WARNING: CONTINUOUS REBOOT SCRIPT")
        print("=" * 60)
        print("This script will:")
        print("- Continuously reboot your Ubuntu system")
        print("- Log each reboot with timestamp and counter")
        print("- Only stop when manually interrupted (Ctrl+C)")
        print("- Cause system downtime and potential data loss")
        print()
        print("Current reboot counter:", self.counter)
        print("Log file location:", LOG_FILE)
        print("Counter file location:", COUNTER_FILE)
        print("Delay between reboots:", DELAY_SECONDS, "seconds")
        print("=" * 60)
        
        response = input("Are you ABSOLUTELY sure you want to continue? (type 'YES' to proceed): ")
        return response == "YES"
    
    def perform_reboot(self):
        """Execute the system reboot"""
        try:
            # Use systemctl for clean reboot
            subprocess.run(['systemctl', 'reboot'], check=True)
        except subprocess.CalledProcessError:
            try:
                # Fallback to reboot command
                subprocess.run(['reboot'], check=True)
            except subprocess.CalledProcessError:
                # Last resort - direct system call
                os.system('reboot')
    
    def run(self):
        """Main execution loop"""
        # Check privileges
        if not self.check_privileges():
            return 1
        
        # Get user confirmation
        if not self.confirm_action():
            print("Operation cancelled by user.")
            return 0
        
        try:
            while True:
                self.counter += 1
                self.save_counter()
                
                # Log the reboot attempt
                self.log_message(f"Initiating reboot (waiting {DELAY_SECONDS}s)")
                
                # Countdown
                for i in range(DELAY_SECONDS, 0, -1):
                    print(f"Rebooting in {i} seconds... (Press Ctrl+C to cancel)")
                    time.sleep(1)
                
                # Final log before reboot
                self.log_message("Executing reboot now")
                
                # Perform the reboot
                self.perform_reboot()
                
                # This line should never be reached after a successful reboot
                print("ERROR: Reboot command failed!")
                time.sleep(5)
                
        except KeyboardInterrupt:
            print("\nReboot cycle interrupted by user.")
            self.log_message("Reboot cycle interrupted by user")
            return 0
        except Exception as e:
            print(f"Unexpected error: {e}")
            self.log_message(f"Unexpected error: {e}")
            return 1

def main():
    """Main function"""
    rebootter = ContinuousRebooter()
    return rebootter.run()

if __name__ == "__main__":
    sys.exit(main())