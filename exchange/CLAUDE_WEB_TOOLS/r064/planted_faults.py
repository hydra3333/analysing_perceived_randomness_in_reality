"""Plant one fault at a time in the new code, run the new tests, and say whether they notice."""
import subprocess, sys, os
ROOT='/home/claude/analysing_perceived_randomness_in_reality/a_p_r_i_r_DEV/'
CASES=[
('src/research/backup_exclude.py','before_change or installed is None or small in installed or small in ALWAYS_IN','installed is None or small in installed or small in ALWAYS_IN','backup_exclude'),
('src/research/backup_exclude.py','before_change or installed is None or small in installed or small in ALWAYS_IN','before_change or small in (installed or ()) or small in ALWAYS_IN','backup_exclude'),
('src/research/backup_exclude.py','before_change or installed is None or small in installed or small in ALWAYS_IN','before_change or installed is None or small in ALWAYS_IN','backup_exclude'),
('src/research/backup_exclude.py','before_change or installed is None or small in installed or small in ALWAYS_IN','before_change or installed is None or small in installed','backup_exclude'),
('src/research/backup_exclude.py','matches(pattern, database_of(name) or name)','matches(pattern, name)','backup_exclude'),
('src/research/backup_exclude.py',"if not can_be_left_out(path) or (kind == FILE and len(parts) == 1):","if False:",'backup_exclude'),
('src/research/backup_exclude.py',"kind = SECTIONS.get(written[1:-1].strip().lower()) if","kind = SECTIONS.get(written[1:-1].strip().lower(), kind) if",'backup_exclude'),
('src/research/backup_exclude.py',"re.escape(character)","character",'backup_exclude'),
('src/research/backup_exclude.py',"path.startswith(entry.path + '/')","path.startswith(entry.path)",'backup_exclude'),
('src/research/backup.py',"(settings, why, moment, selection)","(settings, why, moment)",'backup_exclude'),
('src/research/backup.py',"        selection = files_to_back_up(settings.tree_root, before_change)","        selection = files_to_back_up(settings.tree_root)",'backup_exclude'),
('src/research/backup_exclude.py',"        if written.startswith('['):","        if written.startswith('[') and written.endswith(']'):",'backup_exclude'),
('src/research/backup_exclude.py',".removesuffix('/').lower()",".rstrip('/').lower()",'backup_exclude'),
('src/research/backup_exclude.py',"and parts[2] in GAMES","",'backup_exclude'),
('src/research/backup_exclude.py',", object_pairs_hook=each_name_once","",'backup_exclude'),
('src/research/backup_exclude.py',"set(record) != RECORD_KEYS or record['format'] != RECORD_FORM","False",'backup_exclude'),
('src/research/backup_exclude.py',"SHA256_FORM.fullmatch(digest) and not NOT","not NOT",'backup_exclude'),
('src/research/backup_exclude.py',"and not NOT_IN_A_PATH.search(path)","",'backup_exclude'),
('src/research/backup_exclude.py',"and not any(part in ('', '.', '..') for part in path.split('/'))\n","\n",'backup_exclude'),
('src/research/backup_exclude.py',"set(section) == SECTION_KEYS | ({'fingerprint'} if is_project else set())","True",'backup_exclude'),
('src/research/backup_exclude.py',"and (not is_project or SHA256_FORM.fullmatch(section['fingerprint']) is not None)","",'backup_exclude'),
('src/research/backup_exclude.py',"and all(type(text) is str for text in texts)","",'backup_exclude'),
('installer/copying.py',"if planner.differing(staged, target.folder, [EXCLUDE_LIST_NAME]):","if False:",'backup_exclude'),
('deploy/db_lists.py',"if name.lower() != CACHE_FOLDER)","if name != CACHE_FOLDER)",'db_lists'),
('installer/receiver.py',"before_change=True,","",'backup_exclude'),
('installer/receiver.py',"SETTINGS_FILE_NAME, EXCLUDE_LIST_NAME, ENV","SETTINGS_FILE_NAME, ENV",'backup_exclude'),
('installer/receiver.py',"if target.fresh and (Path(source_tree) / name).is_file()","if target.fresh",'backup_exclude'),
('installer/copying.py',"target.role == 'QA' and (Path(staged)","(Path(staged)",'backup_exclude'),
('installer/copying.py',"return scope in (SOFTWARE, BOTH) and target.role == 'QA'","return scope == SOFTWARE and target.role == 'QA'",'backup_exclude'),
('installer/copying.py',"        lines.append(backup_list_line(staged, target, scope))\n","",'backup_exclude'),
('src/research/settings.py',"        if inside(root, other) or inside(other, root):\n            raise SettingsRefused(f'{where}: \"{root}\" is {words}","        if inside(root, other):\n            raise SettingsRefused(f'{where}: \"{root}\" is {words}",'backup_exclude'),
('src/research/settings.py',"    return _real_absolute_path(str(folder), where)","    return folder",'backup_exclude'),
('deploy/db_lists.py',"any(_covers(theirs, path) for theirs in project_entries)","False",'db_lists'),
('deploy/db_lists.py',"            if mine.is_pattern:\n                break\n","",'db_lists'),
('deploy/db_lists.py',"not (theirs.is_pattern and mine.kind == FOLDER)","True",'db_lists'),
('deploy/db_lists.py'," or path.lower() == OWNER_LIST.lower():\n                continue",":\n                continue",'db_lists'),
('deploy/db_lists.py',"or never_carried(name) or path","or path",'db_lists'),
('deploy/db_lists.py',"        if part.lower() == CACHE_FOLDER:","        if part == 'no such':",'db_lists'),
('deploy/db_lists.py',"        return None, f'no folder \"{folder}\" is in the DB folder'","        return [], None",'db_lists'),
('deploy/db_lists.py',"            if file_form.is_link(place / name):\n                return None, f'\"{path}\" is a link","            if False:\n                return None, f'\"{path}\" is a link",'db_lists'),
('deploy/release_tools.py',"project.warnings + owner.warnings","project.warnings",'db_delivery'),
('deploy/dev_tools.py',"    for warning in owner.warnings:","    for warning in ():",'db_delivery'),
]
env=dict(os.environ,PYTHONPATH='src:src/methods:tests:deploy:.',OMP_NUM_THREADS='1')
for path,old,new,test in CASES:
    whole=open(ROOT+path,newline='').read(); o,n=old.replace('\n','\r\n'),new.replace('\n','\r\n')
    assert whole.count(o)==1,(path,old,whole.count(o))
    try:
        open(ROOT+path,'w',newline='').write(whole.replace(o,n))
        run=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s','tests','-p',f'test_research_{test}.py'],cwd=ROOT,env=env,capture_output=True,text=True)
    finally:
        open(ROOT+path,'w',newline='').write(whole)
    print('noticed' if run.returncode else 'NOT NOTICED', path.split('/')[-1], '|', old[:70].replace('\n',' '), '->', new[:50].replace('\n',' '),flush=True)
