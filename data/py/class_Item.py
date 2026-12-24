# attempt of solving an error on Render, possibly related to using EssenceSlot in a type annotation before it is defined
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TYPE_CHECKING
import json

from data.py.stat_names_map import stat_names_map
from data.py.calcstat import CalcStat

# some black magic to solve circular dependencies in annotations
if TYPE_CHECKING:
    from data.py.class_EssenceSlot import EssenceSlot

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

            # some black magic to properly handle usage of the other class
            from data.py.class_EssenceSlot import EssenceSlot

            self.itemessences = {
                essence_type: [EssenceSlot(slot_type = essence_type) for _ in range(slots_count)]
                    for essence_type, slots_count
                        in json.loads(self.itemessences).items()
            }

    def derive_stats(self):

        # dictionary of the final display name for each stat and that stat's value coming from the current item
        derived_stats: dict = {
            k : (self.itemstats[v['calcstat']] if v['calcstat'] in self.itemstats else 0)
            for k,v
                in stat_names_map.items()
        }

        # each main stat contributes with a certain magnitude to the secondary stats,
        # where the magnitude is specific for each class and for each stat pair
        for main_stat in ['Might', 'Agility', 'Will', 'Vitality', 'Fate']:

            for stat_name in derived_stats.keys():

                derived_stats[stat_name] += derived_stats[main_stat] * CalcStat(f'RuneKeeperCD{main_stat}To{stat_names_map[stat_name]['calcstat']}', 160)

        # add the contributions of all essences
        for essence_type in self.itemessences.keys():
            for single_essence in self.itemessences[essence_type]:
                if single_essence.item is not None:
                    essence_stats = single_essence.item.derive_stats()
                    derived_stats = {
                        k: derived_stats[k] + essence_stats[k] for k in derived_stats.keys()
                    }

        return derived_stats

    def to_display(self):
        return {
            'itemid': self.itemid,
            'itemname': self.itemname,
            'itemicon': self.itemicon,
            'itemquality': self.itemquality,
            'itemlevel': self.itemlevel,
            'itemtype': self.itemtype,
            'itemtype_display': (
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
            'itemstats_derived': self.derive_stats(),
            'itemessences': {
                k: [None if ess.item is None else ess.item.to_display() for ess in v]
                # v here is a list of EssenceSlot
                for k, v
                    in self.itemessences.items()
            }
        }