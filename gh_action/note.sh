
#准备
# gh auth login
# gh auth login
# gh workflow list

# 启动 action获取一个机器
cd /Users/lul/Documents/test/go_learning
gh workflow run  "reusable-linux"
gh run list --workflow="resuable-fedora.yml"
gh run view <run-id> --log
# get ip address of new machine
/Applications/Tailscale.app/Contents/MacOS/Tailscale status

# 取消action
gh run list
gh run cancel 21425778084
