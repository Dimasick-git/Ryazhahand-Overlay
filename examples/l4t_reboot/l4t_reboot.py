#!/usr/bin/python3
"""
File: l4t_reboot.py
Author: ppkantorski
Description:
    This script is part of the Ryazhahand-Overlay project and is responsible for
    handling the reboot functionality for the project. It interacts with the
    bootloader and configuration files to perform the necessary reboot actions.

    Key Features:
    - Rebooting the system.
    - Backup and restoration of bootloader configurations.
    - Integration with the Ryazhahand-Overlay project.

    Note: Please refer to the project documentation and README.md for detailed
    information on how to use and configure this script within the Ryazhahand-Overlay.

    For the latest updates and contributions, visit the project's GitHub repository.
    (GitHub Repository: https://github.com/Dimasick-git/Ryazhahand-Overlay)

Copyright (c) 2023 ppkantorski
Modifications (c) 2023-2026 Dimasick-git
All rights reserved.
"""
import os, shutil, time

# os.getlogin() raises OSError when there is no controlling terminal
# (autostart/.desktop, SSH, cron). Prefer the environment, fall back to it.
username = os.environ.get("USER") or os.environ.get("LOGNAME")
if not username:
    try:
        username = os.getlogin()
    except OSError:
        username = "root"
bootloader_path = f"/media/{username}/SWITCH SD1/bootloader/"
backup_path = bootloader_path+"hekate_ipl.ini.bak"
config_path = bootloader_path+"hekate_ipl.ini"

print(bootloader_path)
while True:
    if os.path.exists(bootloader_path):
        # Copy and replace the file
        if os.path.exists(backup_path) and os.path.exists(config_path):
            os.remove(config_path)  # Remove the existing destination file
            shutil.copy2(backup_path, config_path)  # Copy the source file to the destination location
            os.remove(backup_path)  # Remove the existing destination file
            break
        else:
            break
    else:
        time.sleep(1)
