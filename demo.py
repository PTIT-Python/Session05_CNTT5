import subprocess
import os

for i in range(10):
    subprocess.run(['mkdir', f'BTVN_{i + 1}'])
    subprocess.run(['touch', f'BTVN_{i + 1}/main.py'])

    os.chdir(f'BTVN_{i + 1}')
    subprocess.run(['git', 'init'])
    subprocess.run(['git', 'add', '.'])
    subprocess.run(['git', 'commit', '-m', f'session0{i + 1}'])
    
    os.chdir(os.path.dirname(__file__))
