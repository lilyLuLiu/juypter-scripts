
from time import sleep
import sys
import os
from dotenv import load_dotenv
load_dotenv()
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.common.run_cmd import run_cmd


work_folder = "/Users/lul/Documents/test/go_learning"

def get_gh_token():
    GITHUB_TOKEN = os.getenv("gh_token")
    if not GITHUB_TOKEN:
        raise ValueError("GITHUB_TOKEN is not set")
    return GITHUB_TOKEN.strip()

def get_tailscale_ip():
    cmd_ip = "tailscale status | grep \"linux   -\" | awk '{print $1}'"
    cmd_status = "tailscale status | grep  'linux   -'"
    for _ in range(5):
        code_status, status, _ = run_cmd(cmd_status)
        if code_status == 0 :
            print("Tailscale is connected.")
            code_ip, ip, _ = run_cmd(cmd_ip)
            if code_ip == 0:
                return ip.strip()
            else:
                print("Failed to get Tailscale IP.")
                sys.exit(1)
        else:
            print("wait Tailscale to connect.")
            sleep(10)
    print("Tailscale is not connected after retries.")
    sys.exit(1)
    

def gh_action_start(action_name, **kwargs):
    GITHUB_TOKEN = get_gh_token()
    login_cmd = f"cd {work_folder} && echo {GITHUB_TOKEN} | gh auth login --with-token"
    param_str = " ".join([f"-f {key}={value}" for key, value in kwargs.items()])
    start_cmd = f"{login_cmd} && gh workflow run {action_name}"
    if param_str:
        start_cmd += f" {param_str}"
    code, out, err = run_cmd(start_cmd, True)
    if code != 0:
        print(f"Error starting the action: {err}")
        sys.exit(1)
    else:
        print(f"Action started successfully: {out}")
    ip = get_tailscale_ip()
    print(f"connect to the machine : ssh runner@{ip}")
    print(f"check details: https://github.com/lilyLuLiu/learn_experiment/actions")

def gh_action_stop(action_name):
    GITHUB_TOKEN = get_gh_token()
    login_cmd = f"cd {work_folder} && echo {GITHUB_TOKEN} | gh auth login --with-token"
    list_run_cmd = f"{login_cmd} && \
        gh run list \
        --workflow={action_name} \
        --limit=1 \
        --json=databaseId \
        --jq '.[0].databaseId'"
    code, list_run_out, list_run_err = run_cmd(list_run_cmd)
    if code != 0:
        print(f"Error listing runs: {list_run_err}")
        return
    run_id = list_run_out.strip()
    stop_cmd = f"{login_cmd} && gh run cancel {run_id}"
    code, out, err = run_cmd(stop_cmd)
    if code != 0:
        print(f"Error stopping the action: {err}")
    else:
        print(f"Action stopped successfully: {out}")