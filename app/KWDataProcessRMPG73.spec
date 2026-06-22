# -*- mode: python ; coding: utf-8 -*-
# Spec de build para KWDataProcessRMPG73 (PyQt6 / Python 3.11 64-bit)
# Reconstruye con:  pyinstaller --noconfirm --clean KWDataProcessRMPG73.spec
import os
from pathlib import Path
from PyInstaller.utils.hooks import collect_submodules, collect_all

ROOT = Path(os.getcwd())

# --- Recolectar TODOS los .pyd del proyecto en su ruta relativa ---
# Algunos .pyd (p.ej. globalModulesShare/R9T2FG5Y.pyd, VersionCheck.pyd, kuchotsa.pyd)
# se importan desde dentro de modulos compilados, por lo que el analisis estatico
# de PyInstaller no los detecta. Los agregamos explicitamente como binarios.
project_binaries = []
for pyd in ROOT.rglob("*.pyd"):
    rel = pyd.relative_to(ROOT)
    if rel.parts[0] in (".venv", "build", "dist"):
        continue
    dest_dir = str(rel.parent) if str(rel.parent) != "." else "."
    project_binaries.append((str(pyd), dest_dir))

datas = []
binaries = list(project_binaries)
# tkinter se importa dentro de un .pyd compilado (WebScraping), invisible al
# analisis estatico; al declararlo aqui se activa el hook que empaca Tcl/Tk.
hiddenimports = ['pyodbc', 'TW3L1RRZ', 'tkinter', 'tkinter.messagebox', 'tkinter.filedialog']
# Dependencias que pueden importarse SOLO desde modulos .pyd compilados
# (invisibles al analisis estatico de PyInstaller). Se declaran para forzar
# su inclusion y la de sus hooks.
hiddenimports += [
    'pandas', 'numpy', 'xlrd', 'requests', 'urllib3',
    'psutil', 'cryptography', 'lxml', 'lxml.etree', 'dotenv',
]
# Libs puras con submodulos importados dinamicamente desde .pyd: traer todo.
for pkg in ('openpyxl', 'bs4', 'dateutil'):
    hiddenimports += collect_submodules(pkg)
hiddenimports += collect_submodules('Reports_Logic')

# Incluir TODOS los .py de Reports_Logic como modulos. collect_submodules no
# recorre carpetas sin __init__.py (p.ej. globalModulesShare, KenworthEste/Controller)
# y esos modulos se importan de forma dinamica desde .pyd compilados.
for py in ROOT.joinpath("Reports_Logic").rglob("*.py"):
    rel = py.relative_to(ROOT)
    if "__pycache__" in rel.parts:
        continue
    parts = list(rel.with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    mod = ".".join(parts)
    if mod and mod not in hiddenimports:
        hiddenimports.append(mod)

for pkg in ('polars', 'polars_runtime_32', 'great_tables', 'altair'):
    tmp_ret = collect_all(pkg)
    datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]


a = Analysis(
    ['login.py'],
    pathex=['.'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='KWDataProcessRMPG73',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['Source\\LOGO_KREI_3.ico'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='KWDataProcessRMPG73',
)
