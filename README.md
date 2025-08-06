# Continuous Reboot System for Ubuntu

⚠️ **EXTREME WARNING: This system will continuously reboot your Ubuntu host!** ⚠️

## Overview

This system consists of a Python script that reboots the Ubuntu host continuously, maintaining a counter and timestamp for each reboot. It's designed for testing scenarios where you need to verify system behavior across multiple reboots.

## Files

- `continuous_reboot.py` - Main Python script that handles rebooting with counter and timestamp
- `continuous-reboot.service` - Systemd service file for automatic startup
- `setup_continuous_reboot.sh` - Setup script for easy installation
- `README.md` - This documentation file

## Features

- **Persistent Counter**: Tracks reboot count across system restarts
- **Timestamping**: Logs exact date/time of each reboot attempt
- **Comprehensive Logging**: Logs to both file and console
- **Safety Checks**: Requires root privileges and includes warnings
- **Systemd Integration**: Automatically starts after each boot
- **Error Handling**: Graceful handling of errors and interruptions

## Installation

1. **Run the setup script as root**:
   ```bash
   sudo bash setup_continuous_reboot.sh
   ```

2. **Confirm installation** by typing `YES` when prompted

3. **The system will be configured but not started automatically**

## Usage

### Starting Continuous Reboots

**Option 1: Start immediately**
```bash
sudo systemctl start continuous-reboot.service
```

**Option 2: Start on next boot**
The service is automatically enabled and will start on the next reboot.

### Stopping Continuous Reboots

**Before the next reboot, disable the service**:
```bash
sudo systemctl disable continuous-reboot.service
sudo systemctl stop continuous-reboot.service
```

### Manual Execution

You can also run the script manually:
```bash
sudo python3 /usr/local/bin/continuous_reboot.py
```

## Monitoring

### View Logs
```bash
# View continuous reboot logs
sudo tail -f /var/log/continuous_reboot.log

# View systemd service logs
sudo journalctl -u continuous-reboot.service -f

# Check current counter
cat /var/log/reboot_counter.txt
```

### Check Service Status
```bash
sudo systemctl status continuous-reboot.service
```

## Safety Considerations

1. **Use in isolated environments only** - Never run this on production systems
2. **Have a recovery plan** - Ensure you can access the system via console/IPMI
3. **Disable before maintenance** - Always disable the service before system maintenance
4. **Monitor disk space** - Log files will grow over time
5. **Network dependencies** - Ensure critical services can handle frequent reboots

## How It Works

1. **Boot Process**: System boots normally
2. **Service Start**: Systemd starts the continuous-reboot service
3. **Counter Update**: Script reads/increments the reboot counter
4. **Logging**: Current counter and timestamp are logged
5. **Reboot**: System executes `sudo reboot` command
6. **Repeat**: Process repeats after each boot

## Log Format

The logs include:
- Timestamp of reboot attempt
- Reboot counter number
- Any errors or warnings
- Service status information

Example log entry:
```
2024-01-15 10:30:45 - INFO - Reboot #42 - Timestamp: 2024-01-15 10:30:45
```

## Troubleshooting

### Service Won't Start
```bash
sudo systemctl status continuous-reboot.service
sudo journalctl -u continuous-reboot.service
```

### Counter Not Incrementing
Check file permissions:
```bash
ls -la /var/log/reboot_counter.txt
```

### Stopping Emergency
If you need to stop the reboots immediately:
1. Boot into recovery mode or single-user mode
2. Disable the service: `systemctl disable continuous-reboot.service`
3. Remove the service file: `rm /etc/systemd/system/continuous-reboot.service`

## Uninstallation

```bash
# Disable and stop service
sudo systemctl disable continuous-reboot.service
sudo systemctl stop continuous-reboot.service

# Remove files
sudo rm /etc/systemd/system/continuous-reboot.service
sudo rm /usr/local/bin/continuous_reboot.py
sudo rm /var/log/continuous_reboot.log
sudo rm /var/log/reboot_counter.txt

# Reload systemd
sudo systemctl daemon-reload
```

## Legal Disclaimer

This software is provided "as is" without warranty. Use at your own risk. The authors are not responsible for any system damage, data loss, or other consequences resulting from the use of this software.
