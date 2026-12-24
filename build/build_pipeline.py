"""
    From a terminal opened in the root project folder, call py -m build.build_pipeline --items --icons
"""

from build.items_db.db_01_setup import setup_db
from build.items_db.db_02_parseItems import parseItems
from build.items_db.db_03_parseProgressionsStats import parseProgressionsStats
from build.items_icons.build_itemicons import parseIcons

import logging
import os

from data.py.config import LOGS_DIR

import argparse

parser = argparse.ArgumentParser(description = "split the build step into parts")
parser.add_argument("--items", action = 'store_true')
parser.add_argument("--items-count", type = int, default = None)
parser.add_argument("--icons", action = 'store_true')
cli_args = parser.parse_args()

# all levels go to the terminal
logging.basicConfig(
    level = logging.DEBUG,
    format = '%(asctime)s:%(levelname)s:%(message)s'
)

# turning off the following annoying messages:
# DEBUG:Starting new HTTPS connection (1)
# and
# DEBUG:STREAM b'IHDR'
logging.getLogger('urllib3.connectionpool').setLevel(logging.INFO)
logging.getLogger('PIL.PngImagePlugin').setLevel(logging.INFO)

# this is needed to give the same style to the WARNING messages
formatter = logging.Formatter(
    fmt = '%(asctime)s:%(levelname)s:%(message)s'
)

# --------------------
# ITEMS
# --------------------

if cli_args.items is True:

    # --------------------
    # DATABASE
    # --------------------
    path_to_db = setup_db('lotro-csp.db')

    print('Started processing items...')

    if os.path.exists(LOGS_DIR / 'build_items.log'):
        os.remove(LOGS_DIR / 'build_items.log')

    items_file_handler = logging.FileHandler(LOGS_DIR / 'build_items.log')
    items_file_handler.setLevel(logging.INFO)
    items_file_handler.setFormatter(formatter)

    logger_itemsdb = logging.getLogger('build.items_db.db_02_parseItems')
    logger_itemsdb.addHandler(items_file_handler)

    parseItems(
        path_to_db = path_to_db,
        count = cli_args.items_count
    )

    # --------------------
    # PROGRESSIONS & STATS
    # --------------------

    if os.path.exists(LOGS_DIR / 'build_items_stats.log'):
        os.remove(LOGS_DIR / 'build_items_stats.log')

    progressions_handler = logging.FileHandler(LOGS_DIR / 'build_items_stats.log')
    progressions_handler.setLevel(logging.INFO)
    progressions_handler.setFormatter(formatter)

    logger_progressions = logging.getLogger('build.items_db.db_03_parseProgressionsStats')
    logger_progressions.addHandler(progressions_handler)
    
    parseProgressionsStats(
        path_to_db = path_to_db
    )

# --------------------
# ICONS
# --------------------

if cli_args.icons is True:

    print('Executing icons step...')

    if os.path.exists(LOGS_DIR / 'build_icons.log'):
        os.remove(LOGS_DIR / 'build_icons.log')

    icons_file_handler = logging.FileHandler(LOGS_DIR / 'build_icons.log')

    icons_file_handler.setLevel(logging.INFO)
    icons_file_handler.setFormatter(formatter)

    logger_icons = logging.getLogger('build.items_icons.build_itemicons')
    logger_icons.addHandler(icons_file_handler)

    parseIcons()

print(f'Processed the following: ITEMS = {cli_args.items} // ICONS = {cli_args.icons}')