#!/usr/bin/env python3
"""Create a reproducible skill ZIP and SHA256 file with safe archive paths."""
from __future__ import annotations
import argparse
import hashlib
import stat
import zipfile
from pathlib import Path, PurePosixPath

EXCLUDE={".git",".DS_Store","__pycache__",".pytest_cache",".mypy_cache",".venv","venv"}
FIXED_ZIP_TIME=(1980,1,1,0,0,0)

def package(skill_dir: Path,out_dir: Path)->tuple[Path,str]:
    skill_dir=skill_dir.resolve()
    if not skill_dir.is_dir() or not (skill_dir/"SKILL.md").is_file():
        raise SystemExit("Skill directory must contain SKILL.md")
    out_dir=out_dir.resolve()
    try:
        out_dir.relative_to(skill_dir)
    except ValueError:
        pass
    else:
        raise SystemExit("Output directory must be outside the skill source directory")
    out_dir.mkdir(parents=True,exist_ok=True)
    zip_path=out_dir/f"{skill_dir.name}.zip"
    with zipfile.ZipFile(zip_path,"w") as archive:
        for path in sorted(skill_dir.rglob("*")):
            relative_to_skill=path.relative_to(skill_dir)
            if path.is_symlink():
                raise SystemExit("Refusing symlink inside skill package")
            if any(part in EXCLUDE for part in relative_to_skill.parts):
                continue
            if path.is_dir():
                continue
            if not path.is_file():
                raise SystemExit("Refusing non-regular file in skill package")
            relative=path.relative_to(skill_dir.parent).as_posix()
            pure=PurePosixPath(relative)
            if pure.is_absolute() or ".." in pure.parts or "\\" in relative:
                raise SystemExit(f"Unsafe archive path: {relative}")
            info=zipfile.ZipInfo(relative,date_time=FIXED_ZIP_TIME)
            info.compress_type=zipfile.ZIP_DEFLATED
            info.create_system=3
            info.external_attr=(stat.S_IFREG|0o644)<<16
            info.flag_bits|=0x800
            archive.writestr(info,path.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(zip_path,"r") as archive:
        for member in archive.namelist():
            pure=PurePosixPath(member)
            if pure.is_absolute() or ".." in pure.parts or "\\" in member:
                raise SystemExit(f"Unsafe archive member: {member}")
        corrupt=archive.testzip()
        if corrupt: raise SystemExit(f"Corrupt archive entry: {corrupt}")
    digest=hashlib.sha256(zip_path.read_bytes()).hexdigest()
    (out_dir/f"{skill_dir.name}.zip.sha256").write_text(f"{digest}  {zip_path.name}\n",encoding="utf-8")
    print(f"Created {zip_path} ({zip_path.stat().st_size} bytes)")
    print(f"SHA256 {digest}")
    return zip_path,digest

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("skill_dir",type=Path)
    parser.add_argument("--out",type=Path,default=Path("dist"))
    args=parser.parse_args()
    package(args.skill_dir,args.out)
