import os, subprocess, sys
sys.path.insert(0, r'E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox')
import TASK_T056_layout_check as task
os.environ['PATH'] = r'D:\bad_first' + os.pathsep + os.environ['PATH']
line = r'cmd.exe /d /s /c "tar -xf "D:\tart\a.zip" -C "D:\tart\out""'
for title in ('as Git Bash gives it', "Windows' own first"):
    done = subprocess.run(line, capture_output=True, text=True)
    print(f'{title}: exit code {done.returncode} {done.stdout.strip()} {done.stderr.strip()[:80]}; unpacked: {os.listdir(chr(68) + ":/tart/out")}')
    task.windows_programs_first()
