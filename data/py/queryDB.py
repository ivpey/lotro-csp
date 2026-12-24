from data.py.class_Item import Item
import unicodedata
import sqlite3

from data.py.config import DATA_DIR

def queryDB(
    item_name: str|None = None,
    item_id: int|None = None,
    item_type: str|None = None,
    item_slot: str|None = None
) -> list[Item]:
    
    if item_name is not None:
        item_name = ''.join(c for c in unicodedata.normalize('NFD', item_name) if unicodedata.category(c) != 'Mn')

    with sqlite3.connect(DATA_DIR/'lotro-csp.db') as db:
        # this makes the result of the cursor a dict-like object
        db.row_factory = sqlite3.Row
        query_res = db.cursor().execute(
            """
                select id as itemid,
                        display_name as itemname,
                        icon as itemicon,
                        quality as itemquality,
                        base_level as itemlevel,
                        type as itemtype,
                        slot as itemslot,
                        stats_at_base_level as itemstats,
                        essence_slots as itemessences
                from items
                where (:name is null or name_normalized like :name)
                      and (:id is null or id = :id)
                      and (:type is null or type = :type)
                      and (:slot is null or slot = :slot)
                order by base_level desc
                limit 100
            """,
            {
                'name': None if item_name is None else f'%{item_name}%',
                'id': item_id,
                'type': item_type,
                'slot': item_slot
            }
        ).fetchall()

    return [Item(**dict(single_item)) for single_item in query_res]