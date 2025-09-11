#!/usr/bin/env python

from io import BytesIO
from os import write
import random
from tempfile import TemporaryDirectory
import argparse
import subprocess
from pathlib import Path

from pycdlib import PyCdlib as Dvd

parser = argparse.ArgumentParser()
parser.add_argument('--iso-count', type=int, default=20, help='How many ISOs to generate')
args = parser.parse_args()

def shell(cmd: str) -> None:
    subprocess.run(cmd, shell=True, check=True, stdin=0, stdout=1, stderr=2)

def gen_iso(path: Path) -> None:
    iso = Dvd()
    iso.new()

    iso.add_directory('/VIDEO_TS')

    content = random.randbytes(100_000);
    iso.add_fp(BytesIO(content), len(content), '/VIDEO_TS/VIDEO_TS.IFO')

    content = random.randbytes(100_000);
    iso.add_fp(BytesIO(content), len(content), '/VIDEO_TS/VTS_01_0.IFO')

    for i in range(0, 20):
        n = random.randrange(0, 200_000)
        content = random.randbytes(n)
        iso.add_fp(BytesIO(content), len(content), f'/VIDEO_TS/VID{i:02}.AVI;1')

    iso.write(str(path))

test_data_dir = Path('test-data')

test_data_dir.mkdir(parents=True, exist_ok=True)

for i in range(0, args.iso_count):
    with TemporaryDirectory(prefix="pydvdid2-test-") as dir:
        fname = test_data_dir / f'random{i:03}.iso'
        gen_iso(fname)
        shell(f'7z x {fname} -o{dir}')
        crc64 = subprocess.run(f"pydvdid {dir}", check=True, shell=True, stdin=0, stdout=subprocess.PIPE, stderr=2).stdout.decode('utf-8').replace('|', '')
        with open(test_data_dir / f'random{i:03}.crc64', 'w') as f:
            f.write(crc64)

