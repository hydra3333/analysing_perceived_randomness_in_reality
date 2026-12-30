r"""A tree's settings file, ENVIRONMENT.ini: reading it.

What this file is for
    Every tree (DEV, QA, PROD) has one small settings file at its root, in the form of the integrated design (S6 v0.3
    section 1; REQ-30, Z13, SF-C04). It names the tree's own role and its backup folder, and the PC it was written
    for; it names no tree's folder: the tree is the folder the entry point lies in.
        [environment]
        role = PROD
        backup_root = D:\a_p_r_i_r_backups\PROD
        ; transfer_root = D:\a_p_r_i_r_transfer      (optional: where DEV's Make_Release writes a release)
        ; workers = 2                               (optional: the job's worker processes; absent means 2)
        ; spread = auto                             (optional: "auto" or "off"; absent means auto)
        ; instance = i5                             (optional: a short word, for two trees of one role on a PC)
        ; experiment_db_root = D:\a_p_r_i_r\EXPERIMENT_DB\PROD   (optional: the experiments' own folder)
        pc = I5-4670                                (the PC the file was written for)
    The folder's name must end in the role, so a tree that was copied or renamed runs nothing. backup_root and
    transfer_root are real local folders outside the tree. experiment_db_root is kept as written: only an experiment
    that needs the folder checks it (experiment_folder), so that a wrong one never stops the ordinary work
    (exchange/Claude_R064_Short_Design_v0_2_20261230.md, A6; RAT-200). A file that names another PC than this one is
    a warning at the start of every command (S1 step 1), never a refusal, and no program rewrites the file. A file in
    the earlier form (naming all three trees' folders) is refused, saying that it must be written afresh from
    ENVIRONMENT.example.ini: the one-off step for DEV at the first install (REQ-24). Neither an install nor a copy
    ever writes this file.

Which of the project's own modules it uses
    research.windows_text    the file's text form

What uses it
    src/research_command.py and research/research_job.py (every command, first), infrastructure/backup/backup.py, the
    tools of infrastructure/deploy/, and the tests.
"""
from __future__ import annotations

import configparser
import os
import platform
import re
from dataclasses import dataclass
from pathlib import Path

from research.windows_text import TextRefused, text_of


def pc_name() -> str:
    """This PC's name, as each computed line, the job log and (later) every ZIP's name record it: Windows' own
    COMPUTERNAME, read when it is needed; on another system (the tests' cloud workspace) the host's name. For
    example 'I5-4670'. Nothing is ever refused or made again because of it (the integrated design, S3 v0.5
    section 5 and S6 v0.3 section 2, RAT-163)."""
    return os.environ.get('COMPUTERNAME') or platform.node() or 'unknown'


# The settings file's name, at the root of every tree, and the example it is written from.
SETTINGS_FILE_NAME = 'ENVIRONMENT.ini'
EXAMPLE_FILE_NAME = 'ENVIRONMENT.example.ini'
# The setting that names the folder outside the tree where the experiments keep their databases and reports.
EXPERIMENTS_KEY = 'experiment_db_root'
# The three roles a tree can have.
ROLES = ('DEV', 'QA', 'PROD')
# The words of [environment] spread (RAT-154 section 3), and its meaning when the line is absent.
SPREAD_VALUES = ('auto', 'off')
SPREAD_DEFAULT = 'auto'
# A tree's own Python environment, a folder at its root (built by the owner's two scripts; left out of backups).
ENVIRONMENT_FOLDER = '.venv'
# What an instance word and a PC's name may hold: they become parts of a ZIP's name (S6 sections 1 and 2; P9).
WORD_PATTERN = re.compile(r'[A-Za-z0-9]{1,16}')
PC_PATTERN = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]{0,30}')


class SettingsRefused(ValueError):
    """The settings file is missing or wrong, or the folder is not the tree the file says. The message names the
    file, the section and the key, says what was found and what to do."""


@dataclass(frozen=True)
class TreeSettings:
    """What a tree's settings file says, with the tree's folder.

    role: this tree's own role, 'DEV', 'QA' or 'PROD'.  tree_root: the tree's folder, the one its entry point lies
    in.  backup_root: where its backups go.  transfer_root: the optional transfer folder, or None.
    workers: the number the file gives under [environment] workers, or None if it gives none.
    spread: 'auto' or 'off' as the file gives it, or None if it gives none.  instance: the optional instance word,
    or None.  pc: the PC the file was written for.  experiment_db_root: the experiments' folder exactly as written, not
    checked (experiment_folder checks it), or None.
    """
    role: str
    tree_root: Path
    backup_root: Path
    transfer_root: Path | None = None
    workers: int | None = None
    spread: str | None = None
    instance: str | None = None
    pc: str = ''
    experiment_db_root: str | None = None

    @property
    def spread_value(self) -> str:
        """Where this tree's workers run: the file's word, or 'auto' when it has none."""
        return self.spread if self.spread is not None else SPREAD_DEFAULT

    def origins(self) -> tuple:
        """(where the worker count comes from, where spread comes from), in words for the start line."""
        return ('from ENVIRONMENT.ini' if self.workers is not None else 'the default: ENVIRONMENT.ini names none',
                'from ENVIRONMENT.ini' if self.spread is not None else 'the default: ENVIRONMENT.ini names none')

    @property
    def worker_count(self) -> int:
        """How many worker processes this tree's jobs use: the file's number, or the default when it has none
        (two, or one on a PC with a single usable processor)."""
        from research.work_pool import default_workers
        return self.workers if self.workers is not None else default_workers()

    @property
    def venv_dir(self) -> Path:
        """This tree's own Python environment folder."""
        return self.tree_root / ENVIRONMENT_FOLDER

    @property
    def python(self) -> Path:
        """This tree's own Python program, for example G:\\a_p_r_i_r_PROD\\.venv\\Scripts\\python.exe."""
        return self.venv_dir / 'Scripts' / 'python.exe'

    def other_pc(self) -> str | None:
        """The warning's words if the file was written for another PC than this one (S1 step 1; S6 section 1), or
        None. Never a refusal."""
        if self.pc.upper() == pc_name().upper():
            return None
        return (f'this tree\'s {SETTINGS_FILE_NAME} was written for the PC "{self.pc}", but this is "{pc_name()}". '
                f'Check its workers, its backup folder and its .venv; nothing is refused for it, and the file is '
                f'never rewritten by a program.')


def same_folder(a: Path, b: Path) -> bool:
    """True if two paths name the same folder, compared as the operating system compares names (Windows ignores
    letter case). For example same_folder(Path('E:/a'), Path('e:/A')) is True on Windows."""
    return os.path.normcase(str(a)) == os.path.normcase(str(b))


def inside(inner: Path, outer: Path) -> bool:
    """True if `inner` is `outer` itself or lies under it, for example inside(Path('/t/.venv'), Path('/t'))."""
    inner_text, outer_text = os.path.normcase(str(inner)), os.path.normcase(str(outer))
    return inner_text == outer_text or inner_text.startswith(outer_text.rstrip('\\/') + os.sep)


def _real_absolute_path(text: str, where: str) -> Path:
    """Turn one path of the settings file into a Path, refusing a relative path or one that passes through a link.

    text: the value as written, for example 'D:\\a_p_r_i_r_backups\\PROD'.  where: 'file [section] key', for the
    message. Returns the Path. Refuses (SettingsRefused) a path that is not absolute, or that is not its own real
    path (a junction, a link or a substituted drive lies in it), saying which.
    """
    path = Path(text)
    if not text or not path.is_absolute():
        raise SettingsRefused(f'{where}: "{text}" is not an absolute path. Type the full path of the folder.')
    if text.startswith(('\\\\', '//')):
        raise SettingsRefused(f'{where}: "{text}" is a network location. Type the path of a folder on this PC.')
    try:
        if not os.path.isdir(path) and os.stat(path):
            raise SettingsRefused(f'{where}: "{text}" is a file, not a folder. Type the path of a folder.')
    except FileNotFoundError:
        pass                                # a folder not made yet: the first backup makes it
    except OSError as fault:
        raise SettingsRefused(f'{where}: "{text}" cannot be reached ({type(fault).__name__}: {fault}).') from None
    real = Path(os.path.realpath(path))
    if not same_folder(real, path):
        raise SettingsRefused(f'{where}: "{text}" is not its own real path (it resolves to "{real}"): a link, a '
                              f'junction or a substituted drive lies in it. Type the real path.')
    return path


def role_of_text(text: str, file_path) -> str | None:
    """The role a settings file's text names under [environment] role, in either form (this one or the earlier one
    that named all three trees), or None if it names none that can be read. For a backup's facts and DEV's
    comparison tool, which may meet a backup made before this form (S8 section 3)."""
    parser = configparser.ConfigParser(interpolation=None, delimiters=('=',), strict=True)
    parser.optionxform = str
    try:
        parser.read_string(text, source=str(file_path))
    except configparser.Error:
        return None
    role = parser.get('environment', 'role', fallback='').strip()
    return role if role in ROLES else None


def settings_from_text(text: str, file_path, tree_root: Path) -> TreeSettings:
    """What a settings file's text says, checked, for the tree in tree_root.

    text: the file's text.  file_path: where it came from, for the messages.  tree_root: the tree's folder.
    Returns the TreeSettings. Refuses (SettingsRefused), in this order: a text Python's INI reader rejects; a file in
    the earlier form; a missing key; a role that is not DEV, QA or PROD; a workers value that is not a whole number
    of at least 1; a spread value that is not "auto" or "off"; an instance or a PC that is not a short word; a
    backup or transfer folder that is relative, not real, or the tree itself or inside it. (Whether this PC allows
    that many workers is checked by read_settings; the experiments' folder, by experiment_folder.)
    """
    parser = configparser.ConfigParser(interpolation=None, delimiters=('=',), strict=True)
    parser.optionxform = str
    try:
        parser.read_string(text, source=str(file_path))
    except configparser.Error as error:
        raise SettingsRefused(f'{file_path}: not a readable settings file ({error}). Correct the file by '
                              f'hand.') from None
    if any(parser.has_section(name) for name in ROLES):
        raise SettingsRefused(f'{file_path}: this settings file is in the earlier form, which names all three trees. '
                              f'Write it afresh from {EXAMPLE_FILE_NAME} beside it (its role, its backup folder, '
                              f'workers and spread, and this PC\'s name), then run the command again.')

    def value(key: str, required: bool = True) -> str | None:
        """One value under [environment], refusing a missing required key by name."""
        if not parser.has_option('environment', key):
            if required:
                raise SettingsRefused(f'{file_path} [environment] {key}: this setting is missing. Add it to the file '
                                      f'(see {EXAMPLE_FILE_NAME}).')
            return None
        return parser.get('environment', key).strip()

    role = value('role')
    if role not in ROLES:
        raise SettingsRefused(f'{file_path} [environment] role: "{role}" is not one of {", ".join(ROLES)}.')
    workers = value('workers', required=False)
    if workers is not None:
        if not (workers.isascii() and workers.isdigit()) or len(workers) > 6 or int(workers) < 1:
            raise SettingsRefused(f'{file_path} [environment] workers: "{workers}" is not a whole number of at '
                                  f'least 1. Write a number such as 2, or remove the line to use the default.')
        workers = int(workers)
    spread = value('spread', required=False)
    if spread is not None and spread not in SPREAD_VALUES:
        raise SettingsRefused(f'{file_path} [environment] spread: "{spread}" is not one of '
                              f'{" or ".join(SPREAD_VALUES)}. Write one of them, or remove the line for the default '
                              f'({SPREAD_DEFAULT}).')
    instance = value('instance', required=False)
    if instance is not None and not WORD_PATTERN.fullmatch(instance):
        raise SettingsRefused(f'{file_path} [environment] instance: "{instance}" is not a short word of letters and '
                              f'digits. Write one, or remove the line.')
    pc = value('pc')
    if not PC_PATTERN.fullmatch(pc):
        raise SettingsRefused(f'{file_path} [environment] pc: "{pc}" is not a PC\'s name of letters, digits and '
                              f'hyphens. Write this PC\'s name as Windows shows it.')
    folders = {}
    for key in ('backup_root', 'transfer_root'):
        written = value(key, required=key == 'backup_root')
        if written is None:
            folders[key] = None
            continue
        folders[key] = _real_absolute_path(written, f'{file_path} [environment] {key}')
        if inside(folders[key], tree_root) or inside(tree_root, folders[key]):
            raise SettingsRefused(f'{file_path} [environment] {key}: "{folders[key]}" is the tree "{tree_root}", '
                                  f'or lies inside it, or holds it. It must be a folder outside the tree.')
    return TreeSettings(role=role, tree_root=Path(tree_root), backup_root=folders['backup_root'],
                        transfer_root=folders['transfer_root'], workers=workers, spread=spread, instance=instance,
                        pc=pc, experiment_db_root=value(EXPERIMENTS_KEY, required=False))


def experiment_folder(settings: TreeSettings, name: str) -> Path:
    """The folder one experiment keeps its databases and reports in, made if it is not there yet.

    settings: the tree's.  name: the experiment's own folder, for example 'R_062_PCF'.
    Returns, for example, D:\\a_p_r_i_r\\EXPERIMENT_DB\\DEV\\R_062_PCF. Refuses (SettingsRefused), saying what to
    write, if the settings name no such folder, or one that is not a full real path on this PC, or one that is the tree
    or its backup folder, or lies in either, or holds either; or if it cannot be made. Only an experiment calls this.
    """
    where = f'{settings.tree_root / SETTINGS_FILE_NAME} [environment] {EXPERIMENTS_KEY}'
    if settings.experiment_db_root is None:
        raise SettingsRefused(f'{where}: this setting is missing, and this experiment keeps its databases there. Add a '
                              f'line such as {EXPERIMENTS_KEY} = D:\\a_p_r_i_r\\EXPERIMENT_DB\\{settings.role} (see '
                              f'{EXAMPLE_FILE_NAME}).')
    root = _real_absolute_path(settings.experiment_db_root, where)
    for other, words in ((settings.tree_root, 'the tree'), (settings.backup_root, 'the backup folder')):
        if inside(root, other) or inside(other, root):
            raise SettingsRefused(f'{where}: "{root}" is {words} "{other}", or lies inside it, or holds it. It must be '
                                  f'a folder outside the tree and its backups.')
    folder = root / name
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError as fault:
        raise SettingsRefused(f'{where}: the folder {folder} cannot be made '
                              f'({type(fault).__name__}: {fault}).') from None
    return _real_absolute_path(str(folder), where)


def read_settings(tree_folder: Path, must_be: str | None = None) -> TreeSettings:
    """Read the settings file of the tree in a folder, and check that the folder is the tree the file says.

    tree_folder: the folder the entry point lies in.  must_be: None, or the role the tree must have.
    Returns the TreeSettings. Refuses (SettingsRefused), in this order: no file ("not a tree"); whatever
    settings_from_text refuses; a role that is not the ending of the folder's name; a role other than must_be; a
    workers value this PC does not allow.
    """
    folder = Path(tree_folder)
    file_path = folder / SETTINGS_FILE_NAME
    try:
        text = text_of(file_path.read_bytes(), str(file_path))
    except FileNotFoundError:
        raise SettingsRefused(f'{file_path}: there is no settings file here, so this folder is not a tree. Write '
                              f'{SETTINGS_FILE_NAME} from {EXAMPLE_FILE_NAME} beside it.') from None
    except OSError as error:
        raise SettingsRefused(f'{file_path}: cannot be read ({type(error).__name__}: {error}). Nothing is done; see '
                              f'that the file is an ordinary file this account may read.') from None
    except TextRefused as error:
        raise SettingsRefused(f'{file_path}: not a readable settings file ({error}). Correct the file by '
                              f'hand.') from None
    real_folder = Path(os.path.realpath(folder))
    read = settings_from_text(text, file_path, real_folder)
    if not real_folder.name.endswith(read.role):
        raise SettingsRefused(f'{file_path} [environment] role: the file says {read.role}, but the folder it lies in '
                              f'is named "{real_folder.name}", which does not end with {read.role}. This folder is not '
                              f'the tree its file says: nothing is done here. (A tree that was renamed, or a settings '
                              f'file from another tree, is refused.)')
    if must_be is not None and read.role != must_be:
        raise SettingsRefused(f'{file_path} [environment] role: this tree is {read.role}, but the command means the '
                              f'{must_be} tree. Nothing is done.')
    if read.workers is not None:
        from research.work_pool import check_workers
        reason = check_workers(read.workers)
        if reason:
            raise SettingsRefused(f'{file_path} [environment] workers: {read.workers}: {reason}. Write a smaller '
                                  f'number, or remove the line to use the default.')
    return read
