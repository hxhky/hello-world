#!/bin/bash

# Setup script for continuous reboot system
# WARNING: This will make your system reboot continuously!

set -e

echo "========================================="
echo "CONTINUOUS REBOOT SETUP SCRIPT"
echo "WARNING: This will make your system reboot continuously!"
echo "========================================="

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "Error: This script must be run as root (use sudo)"
    exit 1
fi

# Confirm with user
read -p "Are you absolutely sure you want to set up continuous reboots? (type 'YES' to confirm): " confirm
if [ "$confirm" != "YES" ]; then
    echo "Setup cancelled."
    exit 0
fi

echo "Setting up continuous reboot system..."

# Copy Python script to system location
cp /workspace/continuous_reboot.py /usr/local/bin/
chmod +x /usr/local/bin/continuous_reboot.py

# Update service file to use system location
sed 's|/workspace/continuous_reboot.py|/usr/local/bin/continuous_reboot.py|' /workspace/continuous-reboot.service > /etc/systemd/system/continuous-reboot.service

# Create log directory if it doesn't exist
mkdir -p /var/log

# Set proper permissions
chmod 644 /etc/systemd/system/continuous-reboot.service
chown root:root /usr/local/bin/continuous_reboot.py
chown root:root /etc/systemd/system/continuous-reboot.service

# Reload systemd and enable service
systemctl daemon-reload
systemctl enable continuous-reboot.service

echo "Setup complete!"
echo ""
echo "The system will start continuous reboots on next boot."
echo "To start immediately, run: systemctl start continuous-reboot.service"
echo ""
echo "To disable (before rebooting), run: systemctl disable continuous-reboot.service"
echo "Logs will be available in: /var/log/continuous_reboot.log"
echo "Counter will be stored in: /var/log/reboot_counter.txt"