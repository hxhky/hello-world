# Continuous Ubuntu Reboot Script

⚠️ **DANGER: This script will continuously reboot your system!** ⚠️

## Overview

This Python script continuously reboots an Ubuntu host system while maintaining a persistent counter and timestamp log. It's designed for testing scenarios, system stress testing, or automated reboot cycles in controlled environments.

## Features

- **Persistent Counter**: Maintains reboot count across system restarts
- **Timestamp Logging**: Records exact time of each reboot attempt
- **Safety Mechanisms**: Multiple confirmation prompts and interrupt handling
- **Graceful Shutdown**: Responds to Ctrl+C and system signals
- **Privilege Checking**: Ensures script runs with necessary permissions
- **Multiple Reboot Methods**: Falls back through different reboot commands
- **Comprehensive Logging**: Logs to both console and persistent file

## Files Created

- `/var/log/continuous_reboot.log` - Main log file with timestamps and messages
- `/var/log/reboot_counter.txt` - Persistent counter storage

## Requirements

- Ubuntu Linux system
- Python 3.6 or higher
- Root/sudo privileges
- `systemctl` command (preferred) or `reboot` command

## Usage

### Basic Usage

```bash
sudo python3 continuous_reboot.py
```

### Step-by-Step Process

1. **Run the script with sudo privileges**:
   ```bash
   sudo python3 continuous_reboot.py
   ```

2. **Review the warning message** - The script will display:
   - Current reboot counter
   - Log file locations
   - Safety warnings
   - Configuration details

3. **Confirm execution** - Type `YES` (exactly) to proceed

4. **Monitor the countdown** - 30-second delay before each reboot

5. **Stop if needed** - Press `Ctrl+C` to interrupt the cycle

## Configuration

Edit the script to modify these settings:

```python
LOG_FILE = "/var/log/continuous_reboot.log"      # Log file location
COUNTER_FILE = "/var/log/reboot_counter.txt"     # Counter file location
DELAY_SECONDS = 30                               # Wait time before reboot
```

## Safety Features

### Confirmation Prompts
- Requires typing "YES" to start
- Displays clear warnings about system impact
- Shows current configuration

### Interrupt Handling
- Responds to `Ctrl+C` (SIGINT)
- Handles SIGTERM gracefully
- Logs interruption events

### Privilege Checks
- Verifies root/sudo access before starting
- Provides clear error messages for insufficient privileges

### Countdown Timer
- 30-second delay before each reboot
- Allows cancellation during countdown
- Visual feedback of remaining time

## Log Format

Each log entry includes:
```
[YYYY-MM-DD HH:MM:SS] Reboot #N: Message
```

Example:
```
[2024-01-15 14:30:25] Reboot #1: Initiating reboot (waiting 30s)
[2024-01-15 14:31:00] Reboot #1: Executing reboot now
[2024-01-15 14:32:15] Reboot #2: Initiating reboot (waiting 30s)
```

## Technical Details

### Reboot Methods (in order of preference)
1. `systemctl reboot` - Systemd clean shutdown
2. `reboot` command - Traditional reboot
3. `os.system('reboot')` - Direct system call

### Error Handling
- File I/O errors for logging
- Permission issues
- Command execution failures
- Unexpected exceptions

### Signal Handling
- SIGINT (Ctrl+C) - User interruption
- SIGTERM - System termination request

## ⚠️ CRITICAL WARNINGS

### System Impact
- **Causes immediate system downtime**
- **May result in data loss if applications are running**
- **Interrupts all running processes**
- **Network connections will be terminated**

### Use Cases
- System stress testing
- Reboot cycle testing
- Hardware stability testing
- Automated testing environments
- **NOT suitable for production systems**

### Precautions
- Save all work before running
- Close all applications
- Ensure no critical processes are running
- Use only in controlled environments
- Have physical access to the system
- Test in virtual machines first

## Stopping the Script

### During Countdown
- Press `Ctrl+C` during the 30-second countdown

### Emergency Stop
- If the system becomes unresponsive, use physical power button
- Access via SSH from another system and kill the process
- Use system recovery methods if needed

## Troubleshooting

### Script Won't Start
- Check if running with `sudo`
- Verify Python 3 is installed
- Ensure script has execute permissions

### Logs Not Created
- Check disk space in `/var/log/`
- Verify write permissions
- Check if `/var/log/` directory exists

### Reboot Fails
- Verify `systemctl` is available
- Check if `reboot` command exists
- Ensure sufficient system privileges

## Example Output

```
============================================================
WARNING: CONTINUOUS REBOOT SCRIPT
============================================================
This script will:
- Continuously reboot your Ubuntu system
- Log each reboot with timestamp and counter
- Only stop when manually interrupted (Ctrl+C)
- Cause system downtime and potential data loss

Current reboot counter: 0
Log file location: /var/log/continuous_reboot.log
Counter file location: /var/log/reboot_counter.txt
Delay between reboots: 30 seconds
============================================================
Are you ABSOLUTELY sure you want to continue? (type 'YES' to proceed): YES

[2024-01-15 14:30:25] Reboot #1: Initiating reboot (waiting 30s)
Rebooting in 30 seconds... (Press Ctrl+C to cancel)
Rebooting in 29 seconds... (Press Ctrl+C to cancel)
...
[2024-01-15 14:31:00] Reboot #1: Executing reboot now
```

## License

This script is provided as-is for educational and testing purposes. Use at your own risk.

---

**Remember: This script will continuously reboot your system. Use with extreme caution!**
