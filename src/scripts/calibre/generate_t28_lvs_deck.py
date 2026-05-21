#!/usr/bin/env python3
"""Generate a run-specific T28 LVS deck from the Calibre_Assets LVS runset deck."""
from __future__ import annotations

import os
from pathlib import Path

BASE_DECK = Path(os.environ["AMS_IO_LVS_BASE_DECK"])
OUT_DECK = Path(os.environ["AMS_IO_LVS_OUT_DECK"])
TOP_CELL = os.environ["AMS_IO_LVS_TOP_CELL"]
LAYOUT_PATH = os.environ["AMS_IO_LVS_LAYOUT_PATH"]
NETLIST_PATH = os.environ["AMS_IO_LVS_NETLIST_PATH"]
RUN_DIR = os.environ["AMS_IO_LVS_RUN_DIR"]
DFM_DIR = os.environ.get("AMS_IO_LVS_DFM_DIR", "/opt/techlib/TSMC28mmWave/ANALOG_Nov_2021/Calibre/lvs/DFM")

EXTRA_SOURCE_FILES = [
    "/home/jpwang/storage/galileo_bkp/Design_Setup/tsmc28/digital_spi/tcbn28hpcplusbwp12t30p140lvt_170a.spi",
    "/home/jpwang/storage/galileo_bkp/Design_Setup/tsmc28/digital_spi/tcbn28hpcplusbwp12t30p140hvt_170a.spi",
    "/opt/techlib/TSMC28/DIGITAL/hvt/Back_End/spice/tcbn28hpcplusbwp7t30p140hvt_110a/tcbn28hpcplusbwp7t30p140hvt_110a.spi",
    "/home/jpwang/storage/galileo_bkp/Design_Setup/tsmc28/digital_spi/tcbn28hpcplusbwp12t30p140_170a.spi",
    "/opt/techlib/TSMC28mmWave/IO/tphn28hpcpgv18_170a/0971001_20180621/tphn28hpcpgv18_110a_spi/TSMCHOME/digital/Back_End/spice/tphn28hpcpgv18_110a/tphn28hpcpgv18.spi",
]

missing = [str(p) for p in [BASE_DECK, Path(DFM_DIR), *map(Path, EXTRA_SOURCE_FILES)] if not p.exists()]
if missing:
    raise SystemExit("Missing LVS asset(s):\n" + "\n".join(missing))

source_paths = " ".join(f'"{p}"' for p in [*EXTRA_SOURCE_FILES, NETLIST_PATH])
text = BASE_DECK.read_text()
replacements = {
    'LAYOUT PRIMARY "lvs_top"': f'LAYOUT PRIMARY "{TOP_CELL}"',
    'LAYOUT PATH "lvs_top.gds"': f'LAYOUT PATH "{LAYOUT_PATH}"',
    'SOURCE PRIMARY "lvs_top"': f'SOURCE PRIMARY "{TOP_CELL}"',
    'SOURCE PATH "lvs_top.cdl"': f'SOURCE PATH {source_paths}',
    'DRC RESULTS DATABASE "calibre_drc.db" ASCII': f'DRC RESULTS DATABASE "{RUN_DIR}/{TOP_CELL}.lvs.drc.db" ASCII',
    'DRC SUMMARY REPORT "calibre_drc.sum"': f'DRC SUMMARY REPORT "{RUN_DIR}/{TOP_CELL}.lvs.drc.summary"',
    'ERC RESULTS DATABASE "calibre_erc.db" ASCII': f'ERC RESULTS DATABASE "{RUN_DIR}/{TOP_CELL}.lvs.results" ASCII',
    'ERC SUMMARY REPORT "calibre_erc.sum"': f'ERC SUMMARY REPORT "{RUN_DIR}/{TOP_CELL}.lvs.erc.summary"',
    'LVS REPORT "lvs.rep"': f'LVS REPORT "{RUN_DIR}/{TOP_CELL}.lvs.summary"',
    'MASK SVDB DIRECTORY "svdb" QUERY': f'MASK SVDB DIRECTORY "{RUN_DIR}/svdb" QUERY',
    'MASK SVDB DIRECTORY "svdb" XRC SI': f'MASK SVDB DIRECTORY "{RUN_DIR}/svdb" XRC SI',
    'MASK SVDB DIRECTORY "svdb" XRC': f'MASK SVDB DIRECTORY "{RUN_DIR}/svdb" XRC',
    'INCLUDE ./DFM/': f'INCLUDE {DFM_DIR}/',
}
for old, new in replacements.items():
    text = text.replace(old, new)
OUT_DECK.write_text(text)
print(f"Generated {OUT_DECK}")
