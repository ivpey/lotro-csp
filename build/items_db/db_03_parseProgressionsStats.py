"""
    Fom the parsed items, find all unique progression IDs corresponding to a linearInterpolationProgression,
    and save them to the "progressions" table.
"""

import sqlite3
import xml.etree.ElementTree as ET
import json
import logging
from build.items_db.db_transforms import parse_essence_slot, parse_slot, parse_type

from data.py.config import SRC_DIR, BUILD_SCRIPTS_ITEMS_DIR

logger = logging.getLogger(__name__)

def parseProgressionsStats(path_to_db: str):
    # comes from https://github.com/LotroCompanion/lotro-data/tree/master/lore
    progressions:ET.Element = ET.parse(SRC_DIR / 'progressions.xml').getroot()

    with sqlite3.connect(path_to_db) as db:
        # need to have an integer here so that our check whether it is in the list of unique progressions works
        db.row_factory = lambda cursor, row: int(row[0])

        all_progressionIDs = db.cursor().execute(
            """
                SELECT json_each.value
                FROM items_interm, json_each(progression_ids)
            """
        ).fetchall()

    unique_progressionIDs = list(set(all_progressionIDs))

    progr_list = []

    for progr in progressions:

        progrId = int(progr.get('identifier'))

        if progrId not in unique_progressionIDs:
            continue

        points = []

        # there are some items for which the progressions are arrayProgression instead of linearInterpolationProgression.
        # these items are weird (Rep Cloak / Virtue Cloak / Race Cloak),
        # and there are also 3 different versions each of a lvl 55 Light and Heavy Shield.
        # in the end, we will not process them
        if progr.tag == 'linearInterpolationProgression':
            for pt in progr.iter('point'):
                points.append(
                    tuple([
                        float(pt.get('x')),
                        float(pt.get('y'))
                    ])
                )
        else:
            logger.warning(f'{progr.get('identifier')} - {progr.tag} - is not a linearInterpolationProgression and will not be processed.')
            continue

        progr_list.append(tuple([progrId, json.dumps(points)]))

    with sqlite3.connect(path_to_db) as db:

        db.cursor().executemany(
            """
                INSERT INTO progressions (id, points)
                VALUES
                (?, ?)
            """,
            progr_list
        )

    with open(BUILD_SCRIPTS_ITEMS_DIR / 'sql/linear_interpolation.sql', 'r', encoding = 'utf-8') as f:
        lin_interp_query:str = f.read()

    logger.info('Starting processing stats...')
    
    with sqlite3.connect(path_to_db) as db:
        db.cursor().executescript(
            f"""
                INSERT INTO items
                {lin_interp_query}
                ;
                
                DROP TABLE items_interm
                ;
            """
        )

    logger.info('Finished processing stats.')