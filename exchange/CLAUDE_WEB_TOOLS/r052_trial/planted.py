"""r052_trial.py with one thing planted, for its rehearsal: python planted.py RAM|COPY <GAME> <new folder>."""
import sys
sys.path.insert(0, 'D:\\')
import db_session
import r052_trial
if sys.argv[1] == 'RAM':
    db_session.installed_ram = lambda: 1024 ** 2        # a PC with 1 MB of RAM: no database fits
else:
    r052_trial.bat = lambda trial, name, words: (1, 0.0, 'planted: the command failed')
sys.exit(r052_trial.main(sys.argv[2:]))
