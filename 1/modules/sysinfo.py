import os
import platform
import shutil
import socket
import sys
def mostrar_sysinfo():
    sinfo = platform.system()
    sinfo2 = platform.release()
    sinfo3 = platform.machine()
    sinfo4 = platform.processor()
    sinfo5 = platform.python_version()
    sinfo6 = socket.gethostname()
    sinfo7 = os.cpu_count()
    sinfo8 = shutil.disk_usage('.')
    total_bytes = sinfo8.total
    total_gb = total_bytes / (1024 ** 3)
    sinfo9 = sys.executable
    print('Host_Name: ' + sinfo6)
    print('System: ' + sinfo)
    print('Release: ' + sinfo2)
    print('Machine: ' + sinfo3)
    print('Processor: ' + sinfo4)
    print('Python_Version: ' + sinfo5)
    print('Cpu count: ', + sinfo7)
    print('Storage: ' + str(round(total_gb, 2)) + ' GB')
    print('Python_Path: ' + sinfo9)
