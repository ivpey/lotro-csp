"""
    A comprehensive item database is maintained over at https://github.com/LotroCompanion/lotro-items-db
    but the XML format needs to be transformed into something more appropriate for quick lookups like JSON or sqlite.

    I went for sqlite, and this script creates the "items" table.
    
    Item stats come as a mapping to progressionIDs from another XML file which we do not process here in the interest of performance.
    At first, for every item's stat we would loop through the progressions XML file until we found the matching progression, and
    then perform the linear interpolation. This would take ~15min for 149k items.

    After splitting the parsing of items and item stats, the items step takes ~4min, and progressions + stats ~1min.
"""

import sqlite3
import xml.etree.ElementTree as ET
import json
import unicodedata
import logging

from build.items_db.db_transforms import parse_essence_slot, parse_slot, parse_type
from data.py.stat_names_map import stat_names_map

from data.py.config import SRC_DIR

logger = logging.getLogger(__name__)

def parseItems(path_to_db: str, count: int | None = None):
    # comes from https://github.com/LotroCompanion/lotro-items-db
    items:ET.Element = ET.parse(SRC_DIR / 'items.xml').getroot()

    stats_to_process:list = [v['itemsdb'] for k, v in stat_names_map.items()]

    logger.info('Started processing items.')

    # there are some items for which the progressions are arrayProgression instead of linearInterpolationProgression.
    
    # these items are weird - some of them do not seem to exist (anymore or at all),
    # and there are also 3 different versions each of a lvl 55 Light and Heavy Shield.

    # in the end, we will not process these items but to find them in the first place, we need
    # to process everything and then save only the good ones in the final table
    #
    # at this point, "items" is empty so we are not actually moving any data
    with sqlite3.connect(path_to_db) as db:
        db.cursor().execute(
            """
                CREATE TABLE items_interm AS
                SELECT *
                FROM items
            """
        )

    # according to the documentation https://docs.python.org/3/library/xml.etree.elementtree.html
    # we take the root element and start iterating over its children.
    # we can discover the structure as
    # for unknown in root.iter():
    # print(unknown, unknown.attrib)
    # and repeating this for as long as there are levels.
    # this way we find that item has a stats element with children stat containing the name of the stat and its progressionID
    for idx, item in enumerate(items.iter('item')):

        if count is not None:
            if idx >= count:
                break

        logger.debug(f'Processing item {idx} / {len(items)}')

        c = item.get('category')
        s = item.get('slot')

        # cosmetics do not have any stats and we do not want to process them;
        # an item will always have a "stats" element which can contain 0 or more children with tag 'stat'
        #
        # similarly, legendary items do not have any stats of their own either
        #
        # grey/yellow items from the very early game also fall within this category
        if len(item.findall('stats')[0].findall('stat')) == 0:
            logger.warning(f'{item.get('key')} - {item.get('name')} - skipping due to no stats.')
            continue

        # lootbox/embers gear has category = ITEM and admissible slots;
        # however, category = ITEM includes also mounts, recipes, housing decorations, traceries, etc. which do not have slot,
        # and anything without a slot does not meet the requirements
        if (c not in ['ARMOUR', 'WEAPON', 'ESSENCE']) and not (
            c == 'ITEM' and s in [
                'EAR', 'NECK', 'WRIST', 'FINGER', 'POCKET',
                'HEAD', 'SHOULDER', 'BACK', 'CHEST', 'HAND', 'LEGS', 'FEET',
                'MAIN_HAND', 'OFF_HAND', 'RANGED_ITEM', 'CLASS_SLOT'
            ]
        ):
            logger.warning(f'{item.get('key')} - {item.get('name')} - inadmissible item.')
            continue        

        item_dict = {}

        # includes diacritics
        item_dict['display_name'] = item.get('name')
        item_dict['unique_id'] = item.get('key')
        item_dict['icon'] = item.get('icon')

        item_dict['slot'] = parse_slot(item)
                

        item_dict['quality'] = item.get('quality')
        item_dict['level'] = int(item.get('level'))

        item_dict['type'] = parse_type(item)

        item_dict['essence_slots'] = parse_essence_slot(item.get('slots'))

        # this will be calculated later - see db_03_parseStats.py
        item_dict['stats'] = {}

        item_dict['progression_ids'] = {}

        for stat in item.iter('stat'):

            progrID = stat.get('scaling')

            # e.g. Lucky Horseshoe passes all the filters for processing but has
            # no progressionID associated with its only stat, Fate - instead it has a constant
            #
            # sometimes scaling is None because it is actually "ranged" - e.g. Greater Dextrous Boots of Finesse
            # and other scalable items for which one progression is applied between lvls 10-50 and another after lvl 50
            if progrID is None:
                logger.warning(f'{item.get('key')} - {item.get('name')} - no progressionID available for {stat.get('name')}.')
                continue

            idb_stat_name = stat.get('name')

            if idb_stat_name in stats_to_process:
                # this is the best time to convert the stat names to the uniform style that we want
                mapped_stat_name = [map['calcstat'] for stat_display_name, map in stat_names_map.items() if map['itemsdb'] == idb_stat_name][0]

                # some stats can have negative effects stored in an OPERATOR attribute as SUBSTRACT
                operator = stat.get('operator')

                if operator is None:
                    multiplier = 1
                elif operator == 'SUBSTRACT':
                    multiplier = -1
                else:
                    multiplier = 1
                    logger.warning(f'{item.get('key')} - {item.get('name')} - unknown OPERATOR for stat {stat.get('name')}.')
    
                item_dict['progression_ids'][mapped_stat_name] = int(progrID)*multiplier

        if len(item_dict['progression_ids']) == 0:
            logger.warning(f'{item.get('key')} - {item.get('name')} - no stats were processed.')
            continue
    
        with sqlite3.connect(path_to_db) as db:
            db.cursor().execute(
                """
                INSERT INTO items_interm
                VALUES
                (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    # id                    # name
                    item_dict['unique_id'], item_dict['display_name'],
                    # name_normalized
                    ''.join(c for c in unicodedata.normalize('NFD', item_dict['display_name']) if unicodedata.category(c) != 'Mn'),
                    # icon             # slot             # quality             # base_level        # type
                    item_dict['icon'], item_dict['slot'], item_dict['quality'], item_dict['level'], item_dict['type'],
                    # stats_at_base_level
                    json.dumps(item_dict['stats']),
                    # progression_ids
                    json.dumps(item_dict['progression_ids']),
                    # essence_slots
                    json.dumps(item_dict['essence_slots'])
                )
            )

    logger.info('Finished processing items.')

if __name__ == '__main__':
    parseItems()