python -m venv .venv
source .venv/bin/activate
# 设置为juypter kernel
python3 -m ipykernel install --user --name=juypterenv --display-name "Python (juypter)"

# install dependencies
pip install -r requirements.txt

# exit the virtual environment
# deactivate
