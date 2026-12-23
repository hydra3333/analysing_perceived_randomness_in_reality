"""Read-only checks of H-1 v130's statements against the clone. Writes nothing in the repository."""
import hashlib, json, os, re, subprocess, sys
R = sys.argv[1]
def sha(p):
    return hashlib.sha256(open(os.path.join(R, p), 'rb').read()).hexdigest()
def git(*a):
    return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout.strip()
print('HEAD', git('rev-parse', 'HEAD'), git('log', '-1', '--format=%ci'))
print('status', repr(git('status', '--porcelain')))
exp = {
 'doc/HANDOVER/Claude_Primary_Handover_H1_v130.md': 'e5f1952cb175d2212d66f06c4e4060fda53099f8a0c13a492f0c6d04fa522122',
 'doc/HANDOVER/Claude_Primary_Handover_H1_v130_introductory_blurb.md': '8ba15fe8e20cdc6198732fa40486c15d4bce377e7309e29722bd5c4ded1b8d67',
 'doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v139_20261224.md': 'c8f87a1f73b0acdcfdd4bf19ba3a9b8d4a50b39c308a38a0512f3389cd52f5de',
 'doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v139_20261224_introductory_blurb.md': '1a365dd486d82b51bbb1141f68b8684233617b18c34318cfc96a83bf73a0dc12',
 'doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md': 'c3578dfd363241fcf5631a17a51690c6f626a85739fed1d74495a0bad1509208',
 'doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md': '4c480abfe0d0976ef4f8bfecaef79a9f909e78a6c06fa8d5ee847be246b9cb6d',
}
for p, e in exp.items():
    got = sha(p)
    print('SHA', 'EQUAL    ' if got == e else 'DIFFERENT', p)
# methods and families
M = os.path.join(R, 'a_p_r_i_r_DEV', 'src', 'methods')
variants = []
for root, dirs, files in os.walk(M):
    if 'VARIANT.json' in files:
        variants.append(os.path.relpath(root, M))
fams = sorted({v.split(os.sep)[0] for v in variants})
flags = sum(os.path.exists(os.path.join(M, v, 'I_AM_INSTALLABLE')) for v in variants)
retired = sum(os.path.exists(os.path.join(M, v, 'I_AM_RETIRED')) for v in variants)
print('variants', len(variants), 'families', len(fams), 'with I_AM_INSTALLABLE', flags, 'with I_AM_RETIRED', retired)
print('flag-like files seen:', sorted({f for v in variants for f in os.listdir(os.path.join(M, v)) if f.isupper() or f.startswith('I_AM') or f.startswith('IN_PLACE')}))
# decision log last entry, CRLF/ASCII of tail
L = open(os.path.join(R, 'exchange/DECISIONS/DECISION_LOG.md'), 'rb').read()
heads = re.findall(rb'(?m)^## (\d+)\. ', L)
print('decision log: last entry', heads[-1].decode(), 'entries headed', len(heads), 'ends CRLF', L.endswith(b'\r\n'))
nums = [int(h) for h in heads]
missing = [n for n in range(nums[0], nums[-1] + 1) if n not in set(nums)]
dups = sorted({n for n in nums if nums.count(n) > 1})
print('  first', nums[0], 'missing numbers', missing[:20], 'duplicated', dups[:20])
print('  last "Next numbers" line:', [l for l in L.decode('latin-1').splitlines() if 'Next numbers' in l][-1].strip())
C = open(os.path.join(R, 'exchange/CONTINUITY_NOW.md'), 'rb').read().decode('latin-1')
print('continuity page Numbers line:', [l for l in C.splitlines() if l.startswith('Next:')][-1])
# slice 1
print('slice 1 commit files:', git('show', '--stat', '--format=%h %s', '9e06e23e').splitlines())
for p in ['a_p_r_i_r_DEV/deploy/db_lists.py', 'a_p_r_i_r_DEV/tests/test_research_db_lists.py', 'a_p_r_i_r_DEV/DB', 'a_p_r_i_r_DEV/Run_Studies.bat', 'a_p_r_i_r_DEV/deploy/file_form.py',
          'exchange/CLAUDE_WEB_TOOLS/r052/model_sketch_v0_3_POWERBALL.sql', 'exchange/CLAUDE_WEB_TOOLS/r052/model_sketch_v0_3_OZLOTTO.sql', 'exchange/CLAUDE_WEB_TOOLS/r052/map_report_headings_v0_3.py',
          'exchange/CLAUDE_WEB_TOOLS/r052/sketch_reader_v0_3.py', 'exchange/CLAUDE_WEB_TOOLS/r052_build/plant_db_lists_faults.py', 'doc/draft_data_model_thoughts']:
    print('exists' if os.path.exists(os.path.join(R, p)) else 'ABSENT', p)
print('grep db_lists users:', git('grep', '-l', 'db_lists', '--', 'a_p_r_i_r_DEV'))
print('newest H-2:', sorted((f for f in os.listdir(os.path.join(R, 'doc/HANDOVER')) if 'H2_v' in f and 'blurb' not in f), key=lambda s: int(re.search(r'H2_v(\d+)', s).group(1)))[-1])
print('newest H-1:', sorted((f for f in os.listdir(os.path.join(R, 'doc/HANDOVER')) if 'H1_v' in f and 'blurb' not in f), key=lambda s: int(re.search(r'H1_v(\d+)', s).group(1)))[-1])
