import os
import shutil, pathlib
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.common.run_cmd import run_cmd


win_folder = "/Users/lul/tmp_mapt/windows"

def prepare_work_folder(folder):
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder, exist_ok=True)

def get_windows():
    prepare_work_folder(win_folder)
    cmd = f"bash {pathlib.Path(__file__).parent}/win-mapt.sh create"
    run_cmd(cmd, realtime=True, timeout=500)

def get_access_token():
    code, user, _ = run_cmd(f"cat {win_folder}/username")
    code, host, _ = run_cmd(f"cat {win_folder}/host")
    token = f"{win_folder}/id_rsa"
    print(f"ssh -i {token} -o StrictHostKeyChecking=no {user.strip()}@{host.strip()}")

def destroy_windows():
    cmd = f"bash {pathlib.Path(__file__).parent}/win-mapt.sh destroy"
    run_cmd(cmd, realtime=True, timeout=500)

def remove_folder():
    shutil.rmtree(win_folder, ignore_errors=True)