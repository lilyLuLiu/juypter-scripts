import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.common.run_cmd import run_cmd
from dotenv import load_dotenv
load_dotenv()

def login_ocp():
    OC_TOKEN = os.getenv("ocp_token")
    if not OC_TOKEN:
        raise ValueError("OC_TOKEN is not set")
    OC_TOKEN = OC_TOKEN.strip()
    cmd_login = f"oc login --token={OC_TOKEN} --server=https://api.gpc.ocp-hub.prod.psi.redhat.com:6443"
    code, out, err = run_cmd(cmd_login)
    if code != 0:
        print(f"Error logging in to OpenShift: {err}")
        raise SystemExit("error")
    else:
        print(f"Logged in to OpenShift successfully: {out}")
    code, out, err = run_cmd("oc project")
    print(f"Current project: {out.strip()}")

def logout_ocp():
    cmd_logout = "oc logout"
    code, out, err = run_cmd(cmd_logout)
    if code != 0:
        print(f"Error logging out of OpenShift: {err}")
        raise SystemExit("error")
    else:
        print("Logged out of OpenShift successfully.")

def check_running_pipelines():
    cmd_check = "tkn pipelinerun list | grep -E '(Running|Pending)'"
    code, out, err = run_cmd(cmd_check)
    if code != 0:
        if out.strip() == "":
            print("No running pipelines found.")
        else:
            raise SystemExit({"error": f"Error checking pipelines: {err}"})
    else:
        if out.strip():
            print(f"Running pipelines:\n{out.strip()}")
        else:
            print("No running pipelines found.")

def check_pipelinerun_search(pipeline_name):
    cmd_check = f"tkn pipelinerun list | grep {pipeline_name}"
    code, out, err = run_cmd(cmd_check)
    if code != 0:
        print(f"Error checking pipelines: {err}")
        if out.strip() == "":
            print(f"No pipelines found matching '{pipeline_name}'.")
        else:
            print(out.strip())
            raise SystemExit("error")
    if out.strip():
        print(f"Pipelines matching '{pipeline_name}':\n{out.strip()}")
    else:
        print(f"No pipelines found matching '{pipeline_name}'.")

def describe_pipelinerun(pipelinerun_name):
    cmd_describe = f"tkn pipelinerun describe {pipelinerun_name}"
    code, out, err = run_cmd(cmd_describe)
    if code != 0:
        print(f"Error describing pipelinerun: {err}")
        raise SystemExit("error")
    else:
        print(f"Pipelinerun details:\n{out.strip()}")

def piplinerun_logs(pipelinerun_name):
    cmd_logs = f"tkn pipelinerun logs {pipelinerun_name}"
    code, out, err = run_cmd(cmd_logs, True)
    if code != 0:
        print(f"Error fetching pipelinerun logs: {err}")
        raise SystemExit("error")
    else:
        print(f"Pipelinerun logs:\n{out.strip()}")

def concurrency_control_logs():
    cmd = f"oc logs deployment/concurrency-control"
    code, out, err = run_cmd(cmd)
    if code != 0:   
        print(f"Error fetching concurrency control logs: {err}")
        raise SystemExit("error")
    else:        
        print(f"Concurrency control logs:\n{out.strip()}")

def check_configmap(configmap_name):
    cmd = f"oc describe configmap/{configmap_name}"
    code, out, err = run_cmd(cmd)
    if code != 0:
        print(f"Error fetching configmap: {err}")
        raise SystemExit("error")
    else:
        print(f"ConfigMap details:\n{out.strip()}")

def modify_configmap(configmap_name, key, value):
    cmd = f"oc set data configmap {configmap_name} {key}={value}"
    code, out, err = run_cmd(cmd)
    if code != 0:
        print(f"Error modifying configmap: {err}")
        raise SystemExit("error")
    else:
        print(f"ConfigMap '{configmap_name}' modified successfully: {out.strip()}")

def get_running_task():
    cmd = f"tkn taskrun list | grep -E '(Running|Pending)'"
    code, out, err = run_cmd(cmd)
    if code != 0:
        if out.strip() == "":
            print(f"No running taskruns found.")
        else:
            print(out.strip())
            raise SystemExit({"error": f"Error checking taskruns: {err}"})
    else:
        if out.strip():
            print(f"Running taskruns:\n{out.strip()}")
        else:
            print(f"No running taskruns found.")

def describe_task(task_name):
    cmd_describe = f"tkn taskrun logs -f {task_name}"
    code, out, err = run_cmd(cmd_describe, True)
    if code != 0:
        print(f"Error describing task: {err}")
        raise SystemExit("error")
    else:
        print(f"Task details:\n{out.strip()}")