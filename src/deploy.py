import os
import shutil
from pathlib import Path

def deploy():
    cwd = os.getcwd()
    public = Path(f"{cwd}/public")
    if public.is_dir():
        del_dir(public)
    public.mkdir()
    src = Path(f"{cwd}/static")
    copy_dir(src, public)


def del_dir(dir: Path):
    if not dir.is_dir():
        return
    dir_list = [dir]
    dir_list.extend(_get_all_dir(dir) or [])
    while dir_list:
        folder = dir_list.pop()
        temp_dir = _get_all_dir(folder)
        if temp_dir:
            del_dir(folder)
            continue
        temp_files = _get_all_files(folder)
        if temp_files:
            del_files(temp_files)
        folder.rmdir()


def del_files(files: list[Path]):
    for file in files:
        file.unlink()


def copy_dir(src: Path, dest: Path):
    src_list = _get_all_dir(src)
    if not src_list:
        return
    copy_files(src, dest)
    while src_list:
        folder = src_list.pop()
        if folder.name == "__pycache__":
            continue
        pub_folder = dest / folder.relative_to(src)
        if not pub_folder.is_dir():
            pub_folder.mkdir(parents=True, exist_ok=True)
        copy_files(folder, pub_folder)
        temp_dir = _get_all_dir(folder)
        if temp_dir:
            src_list.extend(temp_dir)
        

def copy_files(src: Path, dest: Path):
    temp_files = _get_all_files(src)
    if not temp_files:
        return
    for file in temp_files:
        shutil.copy2(file, dest)


def _get_all_dir(dir: Path) -> list[Path] | None:
    temp = [p for p in dir.glob('*') if p.is_dir()]
    return None if len(temp) == 0 else temp


def _get_all_files(dir: Path) -> list[Path] | None:
    temp = [p for p in dir.glob('*') if p.is_file()]
    return None if len(temp) == 0 else temp