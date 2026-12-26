import {renderTooltip} from './renderers.js'
import {getSearchResults, renderSearchResults} from './component-searchbar.js'

globalThis.active_essence_slot = {
    slot_type: null,
    slot_idx: null
}

fetch('/active_item',{
        method: 'GET'
})
    .then(resp_data => {
        return resp_data.json();
    })
    .then(resp_data => {

        if (Object.keys(resp_data).length === 0) {
            return;
        }

        renderTooltip({
            ttElement: document.getElementById('ui-experiment'),
            ttSkeleton: _ui_exp,
            itemdata: resp_data
        });
        document.getElementById('active-item-derived-stats').textContent = JSON.stringify(resp_data.itemstats_derived, undefined, 2);

        document.getElementById('ui-experiment').hidden = false;
    });


const _ui_exp = document.getElementById('ui-experiment').cloneNode(true);

/* set active item or slot an essence in the active item */
document.getElementById('app').addEventListener('mouseup', (event) => {
    const target = event.target.closest('[data-action]');

    if (!target || target.dataset.action !== 'setActive') return;

    let _endpoint = '';
    let _method = '';

    if (target.dataset.itemKind === 'ITEM') {
        _endpoint = '/active_item';
        _method = 'PUT';
    }

    if (target.dataset.itemKind === 'ESSENCE') {
        _endpoint = '/active_item/essence';
        _method = 'PATCH';
    }

    fetch(_endpoint, {
        method: _method,
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            'id': JSON.parse(target.dataset.itemInfo).itemid,
            'slot_type': globalThis.active_essence_slot.slot_type,
            'slot_idx': globalThis.active_essence_slot.slot_idx
        })
    })
        .then(resp_data => {
            return resp_data.json();
        })
        .then(resp_data => {
            renderTooltip({
                ttElement: document.getElementById('ui-experiment'),
                ttSkeleton: _ui_exp,
                itemdata: resp_data
            });
            document.getElementById('active-item-derived-stats').textContent = JSON.stringify(resp_data.itemstats_derived, undefined, 2);
        });

    document.getElementById('ui-experiment').hidden = false;

});

/* set active essence slot */
document.getElementById('app').addEventListener('mouseup', (event) => {
    const target = event.target.closest('[data-action]');

    if (!target || target.dataset.action !== 'setActiveEssenceSlot') return;

    globalThis.active_essence_slot.slot_type = target.dataset.slot;
    globalThis.active_essence_slot.slot_idx = target.dataset.idx;

    getSearchResults({
        'item_type': 'ESSENCE',
        'item_slot': target.dataset.slot
    }).then(response => {
        renderSearchResults(response);
    });
});

/* remove slotted essence */
document.getElementById('app').addEventListener('mouseup', (event) => {
    const target = event.target.closest('[data-action]');

    if (!target || target.dataset.action !== 'removeSlottedEssence') return;

    globalThis.active_essence_slot.slot_type = target.closest('li').dataset.slot;
    globalThis.active_essence_slot.slot_idx = target.closest('li').dataset.idx;

    fetch('/active_item/essence', {
        method: 'PATCH',
        headers: {
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            'id': null,
            'slot_type': globalThis.active_essence_slot.slot_type,
            'slot_idx': globalThis.active_essence_slot.slot_idx
        })
    })
        .then(resp_data => {
            return resp_data.json();
        })
        .then(resp_data => {
            renderTooltip({
                ttElement: document.getElementById('ui-experiment'),
                ttSkeleton: _ui_exp,
                itemdata: resp_data
            });
            document.getElementById('active-item-derived-stats').textContent = JSON.stringify(resp_data.itemstats_derived, undefined, 2);
        });
});