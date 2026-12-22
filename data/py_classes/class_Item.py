# attempt of solving an error on Render, possibly related to using EssenceSlot in a type annotation before it is defined
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal
import json

from stat_names_map import stat_names_map

@dataclass
class Item:
    itemid: str
    itemname: str
    itemicon: str
    itemquality: str
    itemlevel: int
    itemtype: str
    itemslot: str
    itemstats: dict[str, int]
    itemessences: dict[Literal['BASIC', 'WAR', 'NECK', 'BACK', 'PRIMARY', 'VITAL'], list[EssenceSlot]]

    def __post_init__(self):

        if isinstance(self.itemstats, str):
            self.itemstats = json.loads(self.itemstats)

        if isinstance(self.itemessences, str):
            self.itemessences = {
                essence_type: [EssenceSlot(slot_type = essence_type) for _ in range(slots_count)]
                    for essence_type, slots_count
                    in json.loads(self.itemessences).items()
            }

    def to_display(self):
        return {
            'itemid': self.itemid,
            'itemname': self.itemname,
            'itemicon': self.itemicon,
            'itemquality': self.itemquality,
            'itemlevel': self.itemlevel,
            'itemtype': (
                f'{self.itemtype} Armour' if self.itemtype in ['LIGHT', 'MEDIUM', 'HEAVY']
                else
                self.itemslot if self.itemtype == 'JEWELRY'
                else
                f'{self.itemslot} {self.itemtype}' if self.itemtype == 'ESSENCE'
                else self.itemtype
            ).replace('_', ' ').capitalize(),
            'itemslot': self.itemslot.capitalize(),
            'itemstats': {
                stat_display_name:active_stat_value
                for stat_display_name, stat_aliases
                    in stat_names_map.items()
                        for active_stat_name, active_stat_value
                            in self.itemstats.items()
                if stat_aliases['calcstat'] == active_stat_name
            },
            'itemessences': {
                k: [None if ess.item is None else ess.item.to_display() for ess in v]
                # v here is a list of EssenceSlot
                for k, v
                    in self.itemessences.items()
            }
        }

@dataclass
class EssenceSlot:
    slot_type: Literal['BASIC', 'WAR', 'NECK', 'BACK', 'PRIMARY', 'VITAL']
    item: None|Item = None

    def addEssence(self, essence:Item):
        if essence.itemslot != self.slot_type:
            raise TypeError(f'{essence.itemslot} essence cannot go in {self.slot_type} slot.')

        self.item = essence

    def removeEssence(self):
        self.item = None