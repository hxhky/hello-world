#!/usr/bin/env python3
"""
Continuous Reboot Script for Ubuntu
WARNING: This script will continuously reboot your system!
Use with extreme caution and only in controlled environments.
"""

import os
import sys
import time
import datetime
import subprocess
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/continuous_reboot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def read_counter():
    """Read the current reboot counter from file."""
    counter_file = '/var/log/reboot_counter.txt'
    try:
        with open(counter_file, 'r') as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def write_counter(counter):
    """Write the current reboot counter to file."""
    counter_file = '/var/log/reboot_counter.txt'
    try:
        with open(counter_file, 'w') as f:
            f.write(str(counter))
    except Exception as e:
        logger.error(f"Failed to write counter: {e}")

def reboot_system():
    """Execute system reboot command."""
    try:
        logger.info("Executing reboot command...")
        subprocess.run(['sudo', 'reboot'], check=True)
    except subprocess.CalledProcessError as e:
        logger.error(f"Reboot command failed: {e}")
        return False
    except Exception as e:
        logger.error(f"Unexpected error during reboot: {e}")
        return False
    return True

def main():
    """Main function to handle continuous reboots."""
    
    # Safety warning
    print("=" * 60)
    print("WARNING: CONTINUOUS REBOOT SCRIPT")
    print("This script will reboot your system continuously!")
    print("Make sure you understand the consequences before proceeding.")
    print("=" * 60)
    
    # Check if running as root or with sudo privileges
    if os.geteuid() != 0:
        logger.error("This script must be run with sudo privileges!")
        print("Please run with: sudo python3 continuous_reboot.py")
        sys.exit(1)
    
    # Read current counter
    counter = read_counter()
    counter += 1
    
    # Log current reboot attempt
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    logger.info(f"Reboot #{counter} - Timestamp: {timestamp}")
    print(f"Reboot Counter: {counter}")
    print(f"Timestamp: {timestamp}")
    
    # Write updated counter
    write_counter(counter)
    
    # Wait a moment for logging to complete
    time.sleep(2)
    
    # Execute reboot
    if not reboot_system():
        logger.error("Failed to execute reboot command")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Script interrupted by user")
        print("\nScript interrupted. Exiting...")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        sys.exit(1)