# %%
import os
from pathlib import Path
import ctypes

def is_network_drive_windows(path):
    """Windows-only: uses GetDriveType API."""
    drive = os.path.splitdrive(os.path.abspath(path))[0] + "\\"
    drive_type = ctypes.windll.kernel32.GetDriveTypeW(drive)
    
    # Drive type constants:
    # 1 = Unknown, 2 = Removable, 3 = Local, 4 = Network, 5 = CD-ROM, 6 = RAM disk
    return drive_type == 4

# %%
NETWORK_PATH = Path(r"N:\Users\hessmax\temp")
LOCAL_PATH = Path(r"C:\Users\hessmax\temp")


print(is_network_drive_windows(NETWORK_PATH))
print(is_network_drive_windows(LOCAL_PATH))