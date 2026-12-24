# attempt of solving an error on Render, possibly related to using EssenceSlot in a type annotation before it is defined
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TYPE_CHECKING

# some black magic to solve circular dependencies
if TYPE_CHECKING:
    from data.py.class_Item import Item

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