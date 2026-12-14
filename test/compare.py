#!/usr/bin/env python3
"""Pixel-exact comparison: C renderer vs. the ORIGINAL bootscreennx page (core.js) running in Chromium."""
import subprocess, sys, numpy as np
from PIL import Image
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.environ.get('BSNX_REF', ROOT + '/test/reference/out')
CLI = ROOT + '/bsnx_cli'
CASES = {
 'default':         ['holder=Team ReSwitched'],
 'atmo_logo':       ['holder=Team ReSwitched','logo=atmosphere','firmware=18.1.0','emmc=64G','sd=512G'],
 'es_atmo':         ['holder=Team ReSwitched','logo=energystar_atmosphere','firmware=20.5.0','hold_key=L','hold_timing=now'],
 'nologo_nohold':   ['logo=none','hold=0','cfw=sxos','sd=No','emmc=No'],
 'reinx_custom':    ['cfw=reinx','bootloader=My_Loader_X','hold_key=VOL UP'],
 'custom_cfw':      ['name=Zebra_BIOS_x','holder=Foo & Bar Inc.','logo=atmosphere'],
 'rajnx_unknownsd': ['cfw=rajnx','sd=Unknown','emmc=64G'],
}
bad = 0
for name, args in CASES.items():
    subprocess.run([CLI, 'color=808080', 'vga_logo=0', 'year=2019', *args, '--rgba', f'/tmp/{name}.rgba', '--bmp', f'/tmp/{name}.bmp'], check=True)
    mine = np.fromfile(f'/tmp/{name}.rgba', np.uint8).reshape(720, 1280, 4)
    ref  = np.array(Image.open(f'{REF}/{name}.png').convert('RGBA'))
    diff = (mine != ref).any(axis=2)
    n = int(diff.sum())
    msg = f'{name:16s} differing pixels: {n}'
    if n:
        ys, xs = np.where(diff); msg += f'  bbox x[{xs.min()}..{xs.max()}] y[{ys.min()}..{ys.max()}]'
        bad += 1
    # BMP check: must equal reference rotated 90deg CCW, 720x1280, opaque
    bmp = Image.open(f'/tmp/{name}.bmp'); b = np.array(bmp.convert('RGBA'))
    want = np.rot90(ref, 1)
    bn = int((b[..., :3] != want[..., :3]).any(axis=2).sum())
    msg += f' | bmp {bmp.size} mode={bmp.mode} rot-diff: {bn}'
    print(msg)
sys.exit(1 if bad else 0)
