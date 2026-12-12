# The DEV SAME proof (RAT-166), 12 December 2026: the owner's console output

Kept as the record of the proof, as the manual's section 6.3 requires and the reviewer recommended (its review
`exchange/ChatGPT_B1_Acceptance_DEV_SAME_Review_20261212.md`). Copied byte for byte from the owner's pastes into
Claude's chat; nothing edited. Recorded in decision log entries 1032 and 1033.

Steps 1b (the new settings, checked with findstr), 2 (`Backup.bat`: `DEV_3900X_20261212_004855_on_demand.zip`,
exit 0) and 4 (`Make_Installable.bat INFRA`, exit 0; fingerprints engine `c02ca880`, updater `643fb965`, reporting
`27c95da6`, root files `c8796af694c2dd98f4f3f4481ae220451eb83eb78d6070264c5caf8f816244bf`; the flag committed as
`f4be2260`) were pasted as text in the chat and are recorded in entry 1032; they are not repeated here.

## Step 1a: the old settings read (00:47)

```text
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>type ENVIRONMENT.ini
; ENVIRONMENT.example.ini - the example of a tree's settings file (the simple scheme v0.2, section 3.1).
;
; The file has the same form in every tree; only the "role" line differs. Every path is the full real path.
;
; In DEV: copy this file to ENVIRONMENT.ini beside it. The paths below are the project owner's; on another PC,
; put that PC's paths in the copy. Git ignores ENVIRONMENT.ini, so no pull can replace it.
; In QA and PROD the file is written by Create_Tree.bat and is never copied from another tree.
;
; A command works on the folder its own launcher lies in, and first checks that folder: the role must be the
; ending of the folder's name (a_p_r_i_r_DEV, a_p_r_i_r_QA, a_p_r_i_r_PROD), and that role's tree_root must be
; that folder. No two trees share a folder, and no backup folder lies inside a tree.

[environment]
; This tree's role: DEV, QA or PROD.
role = DEV
; Optional, and this tree's own: how many worker processes its jobs use. Left out it is 2 (1 on a PC with a
; single usable processor); 1 means no worker processes at all. The most is this Python's usable logical
; processors, and never more than 30. The results are the same at every count; only the time and the heat differ.
; Changing it needs no rebuild.
;   Recommended for the project owner's PCs (decision log entry 751; measured 6 December 2026, one short run
;   each of invented work, minutes not hours, at a fixed 4 GHz, stock cooler, fan high, an external intake fan):
;   - Ryzen 9 3900X (12 cores): 10. One worker per physical core: 8 workers 183 s, 10 workers 146 s, 12
;     workers 123 s for the same work; the hotter chiplet peaked at 81.0, 83.5 and 86.25 C. 12 was about 19
;     per cent faster than 10; 10 ran cooler (its hotter chiplet's mean over the same 30 seconds of load 3.8 C
;     lower, its peak 2.75 C lower) and leaves two physical cores without a worker (unassigned, not reserved).
;     8 is the conservative choice for a warm room or a very long job. 12 (one worker on every core) is
;     supported but not recommended: the smallest margin to the 90 C stop line, the fan near full speed.
;     On the 3900X, 4, 8 and 12 put the same number of workers on each chiplet whichever way its cache groups
;     pair; 10 puts 5 and 5 if they pair as AMD builds the part (groups 0+1), and 5 and 5 or 6 and 4 otherwise,
;     depending on the actual pairing, which Windows does not report (the start line says UNVERIFIED).
;   - Core i5-4670 (4 cores, no second threads): 4.
;   A balanced placement shares the heat; it does not guarantee a temperature. Watch both chiplets the first
;   time a tree runs at a new count, and stop at 90 C, or earlier if a reading keeps climbing.
workers = 10
;
; Optional, and this tree's own: where the worker processes run (RAT-154). "auto" (also when the line is left
; out): on a 64-bit Windows PC whose processor has two or more groups of cores that share a level-3 cache, each
; worker is given one physical core of its own (both of its threads), dealt as evenly over the chiplets and cache
; groups as Windows' layout and each group's cores allow (the chiplets only where Windows reports them), so that
; two workers are not put on one core while another core has none; the start lines say what was applied, and
; nothing here guarantees a temperature. On the 3900X at 10 workers: cores 0 6 3 9 1 7 4 10 2 8, three in two
; cache groups and two in the other two. With more workers than cores, some cores take two workers, said at the
; start. A processor with one level-3 cache (the i5-4670), or with cores of two kinds (Intel's performance and
; efficiency cores), is left alone, as is any PC whose layout Windows reports inconsistently. "off": never;
; Windows places the workers itself, as before this setting. The job says at its start what was asked and what
; was applied. It changes where the work runs and how warm each part of the processor gets; it cannot change any
; result. Any other word is refused before anything runs.
spread = auto

[DEV]
tree_root = E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
backup_root = T:\a_p_r_i_r_backups\DEV

[QA]
tree_root = T:\a_p_r_i_r_QA
backup_root = T:\a_p_r_i_r_backups\QA

[PROD]
tree_root = G:\a_p_r_i_r_PROD
backup_root = T:\a_p_r_i_r_backups\PROD

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>echo %COMPUTERNAME%
3900X

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```

## Step 3: the .venv rebuilt (00:55)

```text
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>echo %VIRTUAL_ENV%
%VIRTUAL_ENV%

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>python --version
Python 3.15.2

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>move .venv E:\SOFTWARE-Win11\powerball\venv_DEV_earlier_20261212
        1 dir(s) moved.

E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>create_venv.bat
[VENV] Making .venv beside this script with Python 3.15.2 ...
[VENV] SUCCESS: .venv is made beside this script. Next: install_upgrade_dependencies_into_venv.bat. This script installed no package.
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>install_upgrade_dependencies_into_venv.bat
[DEPS] Mode: INSTALL_UPGRADE. The list: Python 3.15.2 and 21 packages, ready-made packages only.
[DEPS] Installing exactly the list ...
Collecting PySocks==1.7.1
  Using cached PySocks-1.7.1-py3-none-any.whl.metadata (13 kB)
Collecting attrs==26.1.0
  Using cached attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
Collecting certifi==2026.11.20
  Using cached certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
Collecting cffi==2.1.1
  Using cached cffi-2.1.1-cp315-cp315-win_amd64.whl.metadata (2.6 kB)
Collecting h11==0.16.0
  Using cached h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
Collecting idna==3.20
  Using cached idna-3.20-py3-none-any.whl.metadata (7.2 kB)
Collecting numpy==2.5.5
  Using cached numpy-2.5.5-cp315-cp315-win_amd64.whl.metadata (6.6 kB)
Collecting outcome==1.3.0.post0
  Using cached outcome-1.3.0.post0-py2.py3-none-any.whl.metadata (2.6 kB)
Collecting pycparser==3.12
  Using cached pycparser-3.12-py3-none-any.whl.metadata (9.7 kB)
Collecting scipy==1.18.1
  Using cached scipy-1.18.1-cp315-cp315-win_amd64.whl.metadata (61 kB)
Collecting selenium==4.54.0
  Using cached selenium-4.54.0-py3-none-any.whl.metadata (7.5 kB)
Collecting sniffio==1.3.1
  Using cached sniffio-1.3.1-py3-none-any.whl.metadata (3.9 kB)
Collecting sortedcontainers==2.4.0
  Using cached sortedcontainers-2.4.0-py2.py3-none-any.whl.metadata (10 kB)
Collecting threadpoolctl==3.8.0
  Using cached threadpoolctl-3.8.0-py3-none-any.whl.metadata (29 kB)
Collecting trio==0.35.0
  Using cached trio-0.35.0-py3-none-any.whl.metadata (8.5 kB)
Collecting trio-websocket==0.12.2
  Using cached trio_websocket-0.12.2-py3-none-any.whl.metadata (5.1 kB)
Collecting typing_extensions==4.16.0
  Using cached typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
Collecting urllib3==2.8.0
  Using cached urllib3-2.8.0-py3-none-any.whl.metadata (7.4 kB)
Collecting websocket-client==1.9.2
  Using cached websocket_client-1.9.2-py3-none-any.whl.metadata (8.3 kB)
Collecting wsproto==1.3.2
  Using cached wsproto-1.3.2-py3-none-any.whl.metadata (5.2 kB)
Collecting xlsxwriter==3.3.4
  Using cached xlsxwriter-3.3.4-py3-none-any.whl.metadata (3.2 kB)
Using cached PySocks-1.7.1-py3-none-any.whl (16 kB)
Using cached attrs-26.1.0-py3-none-any.whl (67 kB)
Using cached certifi-2026.11.20-py3-none-any.whl (127 kB)
Using cached cffi-2.1.1-cp315-cp315-win_amd64.whl (187 kB)
Using cached h11-0.16.0-py3-none-any.whl (37 kB)
Using cached idna-3.20-py3-none-any.whl (69 kB)
Using cached numpy-2.5.5-cp315-cp315-win_amd64.whl (12.7 MB)
Using cached outcome-1.3.0.post0-py2.py3-none-any.whl (10 kB)
Using cached pycparser-3.12-py3-none-any.whl (62 kB)
Using cached scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
Using cached selenium-4.54.0-py3-none-any.whl (12.2 MB)
Using cached trio-0.35.0-py3-none-any.whl (513 kB)
Using cached trio_websocket-0.12.2-py3-none-any.whl (21 kB)
Using cached typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Using cached urllib3-2.8.0-py3-none-any.whl (135 kB)
Using cached websocket_client-1.9.2-py3-none-any.whl (95 kB)
Using cached sniffio-1.3.1-py3-none-any.whl (10 kB)
Using cached sortedcontainers-2.4.0-py2.py3-none-any.whl (29 kB)
Using cached threadpoolctl-3.8.0-py3-none-any.whl (32 kB)
Using cached wsproto-1.3.2-py3-none-any.whl (24 kB)
Using cached xlsxwriter-3.3.4-py3-none-any.whl (192 kB)
Installing collected packages: sortedcontainers, xlsxwriter, websocket-client, urllib3, typing_extensions, threadpoolctl, sniffio, PySocks, pycparser, numpy, idna, h11, certifi, attrs, wsproto, scipy, outcome, cffi, trio, trio-websocket, selenium
Successfully installed PySocks-1.7.1 attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.20 numpy-2.5.5 outcome-1.3.0.post0 pycparser-3.12 scipy-1.18.1 selenium-4.54.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.0 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.4

[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: python.exe -m pip install --upgrade pip
[DEPS] Record of what is installed: transitory_data\dependency_snapshots\environment_20261212_005539_8028.txt
[DEPS] SUCCESS: this .venv holds exactly the list.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>echo %ERRORLEVEL%
0

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```

## Step 5: Run_Research.bat --no-update (01:00 to 01:26)

```text
(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Research.bat --no-update
RESEARCH JOB - START - 2026-12-12 01:00 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 12912
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 17776 15172 19664 21724 23628 5956 8972 18924 10096 21620)
POWERBALL: results on file through draw 1593; 64 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1593); so far 200 forecasts and 200 scores written
POWERBALL: processed target draw 1194 (results on file through 1593); so far 425 forecasts and 425 scores written
POWERBALL: processed target draw 1219 (results on file through 1593); so far 1394 forecasts and 1394 scores written
POWERBALL: processed target draw 1244 (results on file through 1593); so far 2394 forecasts and 2394 scores written
POWERBALL forecasts: 2648 calculated, 2610 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1250 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1249 0 s since handed out; 60 s so far.
POWERBALL: processed target draw 1269 (results on file through 1593); so far 3856 forecasts and 3856 scores written
POWERBALL forecasts: 4601 calculated, 4588 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1282 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1282 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1282 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1282 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1282 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1282 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1282 1 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1282 1 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1282 1 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1282 1 s since handed out; 120 s so far.
POWERBALL: processed target draw 1294 (results on file through 1593); so far 5381 forecasts and 5381 scores written
POWERBALL forecasts: 6611 calculated, 6574 delivered; in flight: E_018/MIX4_ALL_C10_V1 draw 1314 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1314 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1315 0 s since handed out; 180 s so far.
POWERBALL: processed target draw 1319 (results on file through 1593); so far 6906 forecasts and 6906 scores written
POWERBALL: processed target draw 1344 (results on file through 1593); so far 8431 forecasts and 8431 scores written
POWERBALL forecasts: 8566 calculated, 8553 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1347 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1347 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1347 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1347 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1347 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1347 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1347 1 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1347 1 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1347 1 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1347 1 s since handed out; 240 s so far.
POWERBALL: processed target draw 1369 (results on file through 1593); so far 10010 forecasts and 10010 scores written
POWERBALL forecasts: 10532 calculated, 10522 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1378 1 s since handed out; E_004/POLY_LS_W52_D2_V1 draw 1378 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1378 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1378 1 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1378 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1378 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1378 1 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1378 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1378 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1378 1 s since handed out; 301 s so far.
POWERBALL: processed target draw 1394 (results on file through 1593); so far 11610 forecasts and 11610 scores written
POWERBALL forecasts: 12398 calculated, 12398 delivered; in flight: E_007/BETA_SHRINK_W104_C52_V1 draw 1407 0 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1407 0 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1407 0 s since handed out; E_008/HIER_PERIODS_P26_V1 draw 1407 0 s since handed out; E_008/HIER_PERIODS_P52_V1 draw 1407 0 s since handed out; E_009/EXP_DECAY_18_19_V1 draw 1407 0 s since handed out; E_009/EXP_DECAY_37_38_V1 draw 1407 0 s since handed out; E_009/EXP_DECAY_5_6_V1 draw 1407 0 s since handed out; E_010/CONTRAST_S13_L104_V1 draw 1407 0 s since handed out; E_010/CONTRAST_S26_L208_V1 draw 1407 0 s since handed out; 361 s so far.
POWERBALL: processed target draw 1419 (results on file through 1593); so far 13210 forecasts and 13210 scores written
POWERBALL forecasts: 14407 calculated, 14398 delivered; in flight: E_018/MIX4_W208_C10_V1 draw 1438 0 s since handed out; E_041/CTW_D8_V1 draw 1438 0 s since handed out; E_045/ANALOG_E2_K3_V1 draw 1438 0 s since handed out; E_046/SMAP_E2_LOCAL_V1 draw 1438 0 s since handed out; E_041/CTW_D12_V1 draw 1438 0 s since handed out; E_045/ANALOG_E3_K4_V1 draw 1438 0 s since handed out; E_028/SUMMARY_SUM_B3_V1 draw 1438 0 s since handed out; E_046/SMAP_E2_GLOBAL_V1 draw 1438 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1438 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1438 0 s since handed out; 421 s so far.
POWERBALL: processed target draw 1444 (results on file through 1593); so far 14810 forecasts and 14810 scores written
POWERBALL: processed target draw 1469 (results on file through 1593); so far 16410 forecasts and 16410 scores written
POWERBALL forecasts: 16464 calculated, 16446 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1470 0 s since handed out; E_041/CTW_D12_V1 draw 1470 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1470 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1470 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1470 0 s since handed out; E_041/CTW_D8_V1 draw 1470 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1470 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1470 0 s since handed out; E_061/DBB_LABEL_RING_K1_V1 draw 1470 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1470 0 s since handed out; 481 s so far.
POWERBALL: processed target draw 1494 (results on file through 1593); so far 18010 forecasts and 18010 scores written
POWERBALL forecasts: 18509 calculated, 18494 delivered; in flight: E_041/CTW_D12_V1 draw 1502 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1502 0 s since handed out; E_041/CTW_D8_V1 draw 1502 0 s since handed out; E_046/SMAP_E2_LOCAL_V1 draw 1502 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1502 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1502 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1502 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1502 0 s since handed out; E_057/DPP_RIVALS_STATIC_V1 draw 1502 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1502 0 s since handed out; 541 s so far.
POWERBALL: processed target draw 1519 (results on file through 1593); so far 19610 forecasts and 19610 scores written
POWERBALL forecasts: 20517 calculated, 20506 delivered; in flight: E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1534 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1534 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1534 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1534 1 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1534 1 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1534 1 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1534 1 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1534 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1534 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1534 1 s since handed out; 602 s so far.
POWERBALL: processed target draw 1544 (results on file through 1593); so far 21210 forecasts and 21210 scores written
POWERBALL forecasts: 22500 calculated, 22490 delivered; in flight: E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1565 1 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1565 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1565 1 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1565 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1565 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1565 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1565 1 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1565 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1565 1 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1565 1 s since handed out; 662 s so far.
POWERBALL: processed target draw 1569 (results on file through 1593); so far 22810 forecasts and 22810 scores written
POWERBALL: processed target draw 1594 (results on file through 1593); so far 24410 forecasts and 24346 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 24410 calculations (forecasts, NO_FORECASTs and failures), 2952.7 s. Slowest: E_018/MIX4_W104_C10_V1 256.9 s for 347 calls (mean 0.740 s, longest 0.80 s); E_018/MIX4_ALL_C10_V1 256.9 s for 347 calls (mean 0.740 s, longest 0.76 s); E_018/MIX4_W208_C10_V1 179.1 s for 243 calls (mean 0.737 s, longest 0.77 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 164.9 s for 399 calls (mean 0.413 s, longest 0.52 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 163.2 s for 399 calls (mean 0.409 s, longest 0.50 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 449 tables, 132.5 s (longest 0.41 s, draw 1317); prevailing 2 tables, 0.6 s (longest 0.29 s, draw 1593).
POWERBALL ranking reports: 448 calculated, 448 of 449 delivered; in flight: draw 1593 2 s since handed out; 60 s so far.
POWERBALL: reports held are stale: the reporting part changed; the engine changed
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 76.7 s (longest 28.2 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 449 draws, 212.4 s (longest 8.7 s, draw 1593).
POWERBALL: finished. Results on file through draw 1593; written: 24410 forecasts, 24346 scores, 2 series files, 13022 report files. prevailing OV-1: lines for draws 1592 to 1593; score (numerical lower bound) 0.983267352796; reference line 40: not reached
OZLOTTO: results on file through draw 1711; 64 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1711); so far 200 forecasts and 200 scores written
OZLOTTO: processed target draw 1524 (results on file through 1711); so far 425 forecasts and 425 scores written
OZLOTTO forecasts: 917 calculated, 914 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1538 2 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1538 2 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1538 2 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1538 2 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1538 2 s since handed out; E_004/POLY_LS_W52_D2_V1 draw 1538 2 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1538 2 s since handed out; E_003/POLY_LS_W52_D2_V1 draw 1538 2 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1538 2 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1538 2 s since handed out; 61 s so far.
OZLOTTO: processed target draw 1549 (results on file through 1711); so far 1394 forecasts and 1394 scores written
OZLOTTO forecasts: 2120 calculated, 2114 delivered; in flight: E_007/BETA_SHRINK_W52_C52_V1 draw 1568 2 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1568 2 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1568 2 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1568 2 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1568 2 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1568 2 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1568 2 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1568 2 s since handed out; E_004/POLY_LS_W52_D2_V1 draw 1568 2 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1568 2 s since handed out; 122 s so far.
OZLOTTO: processed target draw 1574 (results on file through 1711); so far 2394 forecasts and 2394 scores written
OZLOTTO forecasts: 3198 calculated, 3185 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1589 2 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1589 2 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1589 2 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1589 2 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1589 2 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1589 2 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1589 2 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1589 2 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1589 2 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1589 2 s since handed out; 184 s so far.
OZLOTTO: processed target draw 1599 (results on file through 1711); so far 3856 forecasts and 3856 scores written
OZLOTTO forecasts: 4113 calculated, 4100 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1604 3 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1604 3 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1604 3 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1604 3 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1604 3 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1604 3 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1604 3 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1604 3 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1604 3 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1604 3 s since handed out; 244 s so far.
OZLOTTO forecasts: 5028 calculated, 5015 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1619 3 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1619 3 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1619 3 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1619 3 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1619 3 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1619 3 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1619 3 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1619 3 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1619 3 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1619 3 s since handed out; 306 s so far.
OZLOTTO: processed target draw 1624 (results on file through 1711); so far 5381 forecasts and 5381 scores written
OZLOTTO forecasts: 6119 calculated, 6086 delivered; in flight: E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1637 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1636 0 s since handed out; E_003/POLY_LS_W104_D3_V1 draw 1637 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1636 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1636 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1637 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1637 0 s since handed out; 366 s so far.
OZLOTTO: processed target draw 1649 (results on file through 1711); so far 6906 forecasts and 6906 scores written
OZLOTTO forecasts: 7407 calculated, 7394 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1658 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1658 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1658 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1658 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1658 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1658 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1658 1 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1658 1 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1658 1 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1658 1 s since handed out; 427 s so far.
OZLOTTO: processed target draw 1674 (results on file through 1711); so far 8431 forecasts and 8431 scores written
OZLOTTO forecasts: 9445 calculated, 9434 delivered; in flight: E_004/POLY_LS_W52_D2_V1 draw 1691 1 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1691 1 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1691 1 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1691 1 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1691 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1691 1 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1691 1 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1691 1 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1691 1 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1691 1 s since handed out; 488 s so far.
OZLOTTO: processed target draw 1699 (results on file through 1711); so far 10010 forecasts and 10010 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 10842 calculations (forecasts, NO_FORECASTs and failures), 938.0 s. Slowest: E_018/MIX4_ALL_C10_V1 92.1 s for 135 calls (mean 0.682 s, longest 0.78 s); E_018/MIX4_W104_C10_V1 91.3 s for 135 calls (mean 0.676 s, longest 0.72 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 67.2 s for 187 calls (mean 0.360 s, longest 0.43 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 66.8 s for 187 calls (mean 0.357 s, longest 0.40 s); E_057/DPP_BALANCE_DYNAMIC_V1 61.7 s for 135 calls (mean 0.457 s, longest 0.54 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 237 tables, 60.5 s (longest 0.37 s, draw 1579); prevailing 3 tables, 0.9 s (longest 0.32 s, draw 1711).
OZLOTTO: reports held are stale: the reporting part changed; the engine changed
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 15.2 s (longest 5.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 237 draws, 62.7 s (longest 3.8 s, draw 1711).
OZLOTTO: finished. Results on file through draw 1711; written: 10842 forecasts, 10778 scores, 2 series files, 5215 report files. prevailing OV-1: lines for draws 1709 to 1711; score (numerical lower bound) 0.989162791723; reference line 40: not reached
Backup made: T:\a_p_r_i_r_backups\DEV\DEV_3900X_20261212_012427_after_job.zip
RESEARCH JOB - END - 2026-12-12 01:26 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
POWERBALL: finished. Results on file through draw 1593; written: 24410 forecasts, 24346 scores, 2 series files, 13022 report files. prevailing OV-1: lines for draws 1592 to 1593; score (numerical lower bound) 0.983267352796; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1711; written: 10842 forecasts, 10778 scores, 2 series files, 5215 report files. prevailing OV-1: lines for draws 1709 to 1711; score (numerical lower bound) 0.989162791723; reference line 40: not reached
REBUILT (said again): everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
The job finished.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```

## Step 6: compare_science_with_backup.py (exit code: 0, by echo %ERRORLEVEL% afterwards)

```text
(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>.venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py DEV_3900X_20261212_004855_on_demand.zip
COMPARE SCIENCE WITH BACKUP - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV - the backup T:\a_p_r_i_r_backups\DEV\DEV_3900X_20261212_004855_on_demand.zip
Read-only: nothing is written. Every field of every record is compared exactly, by type as well as value, except these, each only as its rule says:
  TIME: envelope.time of forecasts and scores: any value. Why: the clock time at which the line was computed: a line made again is made later. Nothing reads it.
  COMPUTED_IN: envelope.computed_in of forecasts and scores: may become this tree's own role, folder and PC. Why: which tree and PC computed the line: a line made again is computed in this tree, on this PC (the PC was added by the integrated design, S3 v0.5, RAT-163; nothing else about the line may differ). A line the backup has from another tree (after Copy_From_PROD data DEV) may become this tree's, never another's.
  RESULTS_FILE: envelope.results_version and envelope.results_sha256 of forecasts and scores: may change from a version the game's version ledger records to the version on file now, never to another. Why: which version of the accepted results file the line was computed with: a line made again is computed with the file as it is now, which is the same file in the backup and the tree (checked first). What a method was given is in its forecast's content (permitted_view_digest, a digest of exactly the earlier draws it saw), and what was scored is in its score's content (the numbers drawn): both are compared exactly, so a change to any draw a line depends on still shows.
  MADE_LATER: envelope.target_result_on_file of forecasts: may change from false to true, never back, and only for a draw whose result is on file now. Why: whether the draw's result was on file when the forecast was made: a forecast made again for a draw whose result has since arrived is made with the result on file. It is bookkeeping about the tree's files, not part of the forecast; the forecast's content, which is all the method computed, is compared.
  AUDIT_SPLIT: audit of prevailing OV-1 series and OV-1 series over all: whole counts, none negative, with the same total; counts may move from before the result to after it, and to this tree's role, never back. Why: an OV-1 line's audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they do. The number counted, and the line's whole content, are compared exactly.
The engine the stored results were made with: in the backup 0938c84ea0ed...; in the tree c02ca8802078....
The Python and packages the last research job recorded (records/JOB_LOG.jsonl; no part of the result): in the backup: Python 3.15.2; PySocks 1.7.1; PyYAML 6.0.4; Pygments 2.21.0; annotated-types 0.8.0; ast_serialize 0.13.1; attrs 26.1.0; beautifulsoup4 4.15.0; blake3 1.0.12; brotli 1.2.1; build 1.6.1; certifi 2026.11.20; cffi 2.1.1; chardet 7.7.0; charset-normalizer 3.5.3; colorama 0.4.6; h11 0.16.0; html5lib 1.1; idna 3.20; inflate64 1.0.4; installer 1.1.0; libcst 1.9.0; librt 0.17.0; markdown-it-py 4.3.0; mdurl 0.1.2; multivolumefile 0.2.3; mypy 2.4.1; mypy_extensions 1.2.0; nab 0.0.31; nab-index 0.0.31; nab-markersets 0.0.31; nab-project 0.0.31; nab-provider 0.0.31; nab-resolver 0.0.31; numpy 2.5.5; outcome 1.3.0.post0; packaging 26.4; pandas 3.1.2; pathspec 1.1.1; pillow 13.0.0; pip 26.3; pip-review 1.3.0; pipdeptree 4.2.18; psutil 7.2.2; py7zr 1.1.4; pyahocorasick 2.3.1; pybcj 1.0.8; pycparser 3.12; pycryptodomex 3.24.2; pydantic 2.14.4; pydantic_core 2.50.5; pydub 0.25.1; pymediainfo 7.0.1; pyppmd 1.3.1; pyproject_hooks 1.3.3; pystray 0.19.5; python-dateutil 4.0.0; python-dotenv 1.2.4; python-utils 5.0.0; pytz 2026.6; pywin32 312; pywin32-ctypes 0.2.3; requests 2.34.2; rich 15.0.0; scipy 1.18.1; selenium 4.54.0; setuptools 84.2.1; six 1.17.0; sniffio 1.3.1; sockets 1.0.0; sortedcontainers 2.4.0; soupsieve 4.1.3; texttable 1.7.3; threadpoolctl 3.8.0; tomli 2.5.0; trio 0.35.0; trio-websocket 0.12.2; truststore 0.10.5; typing-inspection 0.4.5; typing_extensions 4.16.0; tzdata 2026.6; tzlocal 5.4.5; urllib3 2.8.0; wakepy 1.0.0; webencodings 0.6.1; websocket-client 1.9.2; wheel 0.48.0; wsproto 1.3.2; xlsxwriter 3.3.5.
  in the tree: Python 3.15.2; PySocks 1.7.1; attrs 26.1.0; certifi 2026.11.20; cffi 2.1.1; h11 0.16.0; idna 3.20; numpy 2.5.5; outcome 1.3.0.post0; pip 26.2.2; pycparser 3.12; scipy 1.18.1; selenium 4.54.0; sniffio 1.3.1; sortedcontainers 2.4.0; threadpoolctl 3.8.0; trio 0.35.0; trio-websocket 0.12.2; typing_extensions 4.16.0; urllib3 2.8.0; websocket-client 1.9.2; wsproto 1.3.2; xlsxwriter 3.3.4.
  THEY DIFFER in: PyYAML 6.0.4 -> absent; Pygments 2.21.0 -> absent; annotated-types 0.8.0 -> absent; ast_serialize 0.13.1 -> absent; beautifulsoup4 4.15.0 -> absent; blake3 1.0.12 -> absent; brotli 1.2.1 -> absent; build 1.6.1 -> absent; chardet 7.7.0 -> absent; charset-normalizer 3.5.3 -> absent; colorama 0.4.6 -> absent; html5lib 1.1 -> absent; inflate64 1.0.4 -> absent; installer 1.1.0 -> absent; libcst 1.9.0 -> absent; librt 0.17.0 -> absent; markdown-it-py 4.3.0 -> absent; mdurl 0.1.2 -> absent; multivolumefile 0.2.3 -> absent; mypy 2.4.1 -> absent; mypy_extensions 1.2.0 -> absent; nab 0.0.31 -> absent; nab-index 0.0.31 -> absent; nab-markersets 0.0.31 -> absent; nab-project 0.0.31 -> absent; nab-provider 0.0.31 -> absent; nab-resolver 0.0.31 -> absent; packaging 26.4 -> absent; pandas 3.1.2 -> absent; pathspec 1.1.1 -> absent; pillow 13.0.0 -> absent; pip 26.3 -> 26.2.2; pip-review 1.3.0 -> absent; pipdeptree 4.2.18 -> absent; psutil 7.2.2 -> absent; py7zr 1.1.4 -> absent; pyahocorasick 2.3.1 -> absent; pybcj 1.0.8 -> absent; pycryptodomex 3.24.2 -> absent; pydantic 2.14.4 -> absent; pydantic_core 2.50.5 -> absent; pydub 0.25.1 -> absent; pymediainfo 7.0.1 -> absent; pyppmd 1.3.1 -> absent; pyproject_hooks 1.3.3 -> absent; pystray 0.19.5 -> absent; python-dateutil 4.0.0 -> absent; python-dotenv 1.2.4 -> absent; python-utils 5.0.0 -> absent; pytz 2026.6 -> absent; pywin32 312 -> absent; pywin32-ctypes 0.2.3 -> absent; requests 2.34.2 -> absent; rich 15.0.0 -> absent; setuptools 84.2.1 -> absent; six 1.17.0 -> absent; sockets 1.0.0 -> absent; soupsieve 4.1.3 -> absent; texttable 1.7.3 -> absent; tomli 2.5.0 -> absent; truststore 0.10.5 -> absent; typing-inspection 0.4.5 -> absent; tzdata 2026.6 -> absent; tzlocal 5.4.5 -> absent; wakepy 1.0.0 -> absent; webencodings 0.6.1 -> absent; wheel 0.48.0 -> absent; xlsxwriter 3.3.5 -> 3.3.4. Results made in different environments can differ for that reason alone (A12).
METHODS: 64 in the backup and 64 in the tree; the establishment (IN_PLACE_SINCE) and retirement (I_AM_RETIRED) files of the 64 in both compared byte for byte; missing 0, unexpected 0, changed 0
POWERBALL: the accepted results are the same file in both (version 8, through draw 1593; the version ledger records 8).
POWERBALL: forecasts: 64 lists, 24410 lines in the backup and 24410 in the tree; allowed differences used: COMPUTED_IN 24410, TIME 24410; missing 0, unexpected 0, changed 0
POWERBALL: scores: 64 lists, 24346 lines in the backup and 24346 in the tree; allowed differences used: COMPUTED_IN 24346, TIME 24346; missing 0, unexpected 0, changed 0
POWERBALL: prevailing OV-1 series: 1 lists, 2 lines in the backup and 2 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
POWERBALL: OV-1 series over all: 1 lists, 449 lines in the backup and 449 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
OZLOTTO: the accepted results are the same file in both (version 8, through draw 1711; the version ledger records 8).
OZLOTTO: forecasts: 64 lists, 10842 lines in the backup and 10842 in the tree; allowed differences used: COMPUTED_IN 10842, TIME 10842; missing 0, unexpected 0, changed 0
OZLOTTO: scores: 64 lists, 10778 lines in the backup and 10778 in the tree; allowed differences used: COMPUTED_IN 10778, TIME 10778; missing 0, unexpected 0, changed 0
OZLOTTO: prevailing OV-1 series: 1 lists, 3 lines in the backup and 3 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
OZLOTTO: OV-1 series over all: 1 lists, 237 lines in the backup and 237 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
RESULT: SAME: the methods, each one's establishment and retirement, and every forecast, score and OV-1 line of the tree are the same as in the backup, but for the allowed differences listed above.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```

## Step 7: MEASURE (11:22 to 11:30)

```text
(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Reports.bat
REPORTS - START - 2026-12-12 11:22 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV - LAST
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 23612
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 23084 10712 2444 10244 18856 9424 14304 7944 9708 2940)
POWERBALL: reports made: 0 ranking files written for 0 draws, 0 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 2.5, laws 0.0, tables 0.0, text 0.0, CSV 0.0, workbooks 0.0, print-outs 0.3
OZLOTTO: reports made: 0 ranking files written for 0 draws, 0 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 0.0, tables 0.0, text 0.0, CSV 0.0, workbooks 0.0, print-outs 0.2
REPORTS - END - 2026-12-12 11:22 - every report asked for is made and current.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Reports.bat ALL
REPORTS - START - 2026-12-12 11:22 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV - ALL
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 14192
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 24476 15744 1976 21296 9588 17092 8716 8124 1948 13444)
POWERBALL ranking reports: 448 calculated, 448 of 449 delivered; in flight: draw 1593 7 s since handed out; 60 s so far.
POWERBALL: reports made: 13022 ranking files written for 449 draws, 13022 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 1.4, laws 51.6 (fair-law walks 74.2, summed where they ran), tables 34.9, text 129.5, CSV 77.9, workbooks 8.4, print-outs 0.3
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 218.3 s (longest 8.9 s, draw 1593).
OZLOTTO: reports made: 5215 ranking files written for 237 draws, 5215 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 12.3 (fair-law walks 16.0, summed where they ran), tables 10.2, text 33.3, CSV 23.8, workbooks 3.2, print-outs 0.1
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 63.5 s (longest 3.6 s, draw 1711).
REPORTS - END - 2026-12-12 11:24 - every report asked for is made and current.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Reports.bat ALL --workbooks
REPORTS - START - 2026-12-12 11:24 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV - ALL --workbooks
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 19632
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 17516 21344 20744 20152 10316 10600 15224 23028 21952 19692)
POWERBALL ranking reports: 199 calculated, 199 of 449 delivered; in flight: draw 1344 3 s since handed out; draw 1350 1 s since handed out; draw 1352 0 s since handed out; draw 1348 1 s since handed out; draw 1346 3 s since handed out; draw 1351 0 s since handed out; draw 1349 1 s since handed out; draw 1353 0 s since handed out; draw 1347 2 s since handed out; draw 1345 3 s since handed out; 60 s so far.
POWERBALL ranking reports: 308 calculated, 307 of 449 delivered; in flight: draw 1454 5 s since handed out; draw 1458 1 s since handed out; draw 1462 0 s since handed out; draw 1456 3 s since handed out; draw 1457 2 s since handed out; draw 1459 1 s since handed out; draw 1460 0 s since handed out; draw 1453 5 s since handed out; draw 1461 0 s since handed out; draw 1455 4 s since handed out; 120 s so far.
POWERBALL ranking reports: 391 calculated, 390 of 449 delivered; in flight: draw 1536 7 s since handed out; draw 1537 5 s since handed out; draw 1540 2 s since handed out; draw 1545 0 s since handed out; draw 1538 4 s since handed out; draw 1539 4 s since handed out; draw 1542 1 s since handed out; draw 1544 0 s since handed out; draw 1541 1 s since handed out; draw 1543 0 s since handed out; 180 s so far.
POWERBALL: reports made: 13470 ranking files written for 449 draws, 13022 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 1.4, laws 53.4 (fair-law walks 78.5, summed where they ran), tables 41.1, text 110.7, CSV 73.2, workbooks 1910.1, print-outs 0.3
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 2118.4 s (longest 9.3 s, draw 1584).
OZLOTTO: reports made: 5451 ranking files written for 237 draws, 5215 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 11.8 (fair-law walks 15.9, summed where they ran), tables 10.7, text 37.3, CSV 24.0, workbooks 388.1, print-outs 0.1
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 447.1 s (longest 3.9 s, draw 1705).
REPORTS - END - 2026-12-12 11:30 - every report asked for is made and current.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>powershell -NoProfile -Command "foreach($g in 'POWERBALL','OZLOTTO'){ $f = Get-ChildItem -Recurse -File results\research\$g\reports; '{0}: {1} files, {2:N1} MB' -f $g, $f.Count, (($f | Measure-Object Length -Sum).Sum/1MB) }"
POWERBALL: 13482 files, 2,323.7 MB
OZLOTTO: 5463 files, 601.8 MB

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```

## Step 7, its end: both reports folders deleted, Run_Reports.bat ALL (11:33 to 11:36)

```text
(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>\cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
'\cd' is not recognized as an internal or external command,
operable program or batch file.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>rmdir /s /q results\research\POWERBALL\reports

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>rmdir /s /q results\research\OZLOTTO\reports

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Reports.bat ALL
Traceback (most recent call last):
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\Run_Reports.py", line 35, in <module>
    sys.exit(main())
             ~~~~^^
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\Run_Reports.py", line 30, in main
    exec(code, {'__name__': '__main__', '__file__': str(PROGRAM)})
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research_command.py", line 274, in <module>
    sys.exit(run_command(sys.argv[1:]))
             ~~~~~~~~~~~^^^^^^^^^^^^^^
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research_command.py", line 172, in run_command
    code = checks_then_command(arguments, settings, lock.key, warnings)
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research_command.py", line 203, in checks_then_command
    return the_command(arguments, settings, key)
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research_command.py", line 218, in the_command
    from reporting.report_job import main as reports_main
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\reporting\report_job.py", line 76, in <module>
    from reporting import fair_laws, hit_rates, inventory, measures, method_reports, method_table, printouts
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\reporting\hit_rates.py", line 46, in <module>
    from reporting import fair_laws, measures, ranking_reports
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\reporting\ranking_reports.py", line 53, in <module>
    from reporting import fair_laws, measures, track_table
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\reporting\track_table.py", line 48, in <module>
    from research.forecast_engine import FORECAST, INSUFFICIENT_HISTORY
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research\forecast_engine.py", line 44, in <module>
    from research.variant_folders import Variant, load_method, read_variant
  File "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\src\research\variant_folders.py", line 30, in <module>
    from research.method_flags import PASSED_OVER_NAMES
KeyboardInterrupt
^CTerminate batch job (Y/N)? y

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>rmdir /s /q results\research\POWERBALL\reports
The system cannot find the file specified.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>rmdir /s /q results\research\OZLOTTO\reports
The system cannot find the file specified.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>Run_Reports.bat ALL
REPORTS - START - 2026-12-12 11:33 - the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV - ALL
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 22816
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 4512 20548 9436 17356 19720 22676 20648 15032 22192 19512)
POWERBALL ranking reports: 448 calculated, 448 of 449 delivered; in flight: draw 1593 2 s since handed out; 60 s so far.
WARNING W4: POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: every ranking report (ALL) is being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
POWERBALL: reports made: 13022 ranking files written for 449 draws, 0 removed; 9 other report files written, 0 removed
POWERBALL: seconds: reading 1.4, laws 51.5 (fair-law walks 74.8, summed where they ran), tables 35.0, text 124.6, CSV 82.6, workbooks 8.0, print-outs 0.9
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 213.7 s (longest 8.5 s, draw 1593).
WARNING W4: OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: every ranking report (ALL) is being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
OZLOTTO: reports made: 5215 ranking files written for 237 draws, 0 removed; 9 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 12.4 (fair-law walks 16.2, summed where they ran), tables 10.9, text 35.0, CSV 24.7, workbooks 3.4, print-outs 1.1
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 66.1 s (longest 3.8 s, draw 1711).
WARNING (said again): W4: POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: every ranking report (ALL) is being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
WARNING (said again): W4: OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: every ranking report (ALL) is being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
REPORTS - END - 2026-12-12 11:36 - every report asked for is made and current.

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>powershell -NoProfile -Command "foreach($g in 'POWERBALL','OZLOTTO'){ $f = Get-ChildItem -Recurse -File results\research\$g\reports; '{0}: {1} files, {2:N1} MB' -f $g, $f.Count, (($f | Measure-Object Length -Sum).Sum/1MB) }"
POWERBALL: 13034 files, 1,193.1 MB
OZLOTTO: 5227 files, 363.4 MB

(.venv) E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV>
```
