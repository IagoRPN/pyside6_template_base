# -*- mode: python ; coding: utf-8 -*-
import os
from pathlib import Path

main_file = "main.py"
block_cypher = None
exe_name = "GLFactory.exe"
project_dir = Path(os.path.abspath(SPECPATH))

a = Analysis(
    [main_file],
    pathex=[],
    binaries=[],
    datas = [],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cypher
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cypher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=exe_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    runtime_tmpdir=None,
    onefile=True  # Enable onefile build
)

# To use PyArmor, obfuscate your source files first:
# pyarmor obfuscate --recursive main.py
# Then build with PyInstaller using this spec file.