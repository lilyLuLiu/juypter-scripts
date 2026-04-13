import subprocess
import os
from typing import Optional, Tuple

def run_cmd(cmd: str, realtime: bool = False, timeout: Optional[int] = None) -> Tuple[int, str, str]:
    env = os.environ.copy()
    env.update({
        "HTTP_PROXY": "http://squid.apac.redhat.com:3128",
        "HTTPS_PROXY": "http://squid.apac.redhat.com:3128",
        "ALL_PROXY": "http://squid.apac.redhat.com:3128",
        "NO_PROXY": "localhost,127.0.0.1"
    })
    if realtime:
        # 实时输出模式
        process = subprocess.Popen(
            cmd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env
        )

        stdout = []
        try:
            for line in process.stdout:
                print(line, end="")
                stdout.append(line)
            
            returncode = process.wait(timeout=timeout)
            stderr = process.stderr.read()
        except subprocess.TimeoutExpired:
            process.kill()
            return -1, "", "Command timed out"

        return returncode, "".join(stdout), stderr

    else:
        # 一次性捕获模式
        result = subprocess.run(
            cmd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
            timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr