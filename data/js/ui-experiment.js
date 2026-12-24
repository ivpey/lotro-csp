import {renderTooltip} from './renderers.js'
import {getSearchResults, renderSearchResults} from './component-searchbar.js'

globalThis.active_essence_slot = {
    slot_type: null,
    slot_idx: null
}

fetch('/get_active_item')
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

/* set active item or slot essence in active slot */
document.getElementById('app').addEventListener('mouseup', (event) => {
    const target = event.target.closest('[data-action]');

    if (!target || target.dataset.action !== 'setActiveItem') return;

    let _endpoint = '';
    let _requestData = new FormData();

    if (target.dataset.itemKind === 'ITEM') {

        _endpoint = '/set_active_item';

        _requestData.append('id', JSON.parse(target.dataset.itemInfo).itemid);
    }

    if (target.dataset.itemKind === 'ESSENCE') {

        _endpoint = '/set_active_essence';

        _requestData.append('id', JSON.parse(target.dataset.itemInfo).itemid);
        _requestData.append('slot_type', globalThis.active_essence_slot.slot_type);
        _requestData.append('slot_idx', globalThis.active_essence_slot.slot_idx);
    }

    fetch(_endpoint, {
        method: 'POST',
        body: _requestData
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

    globalThis.active_essence_slot.id = null;
    globalThis.active_essence_slot.slot_type = target.closest('li').dataset.slot;
    globalThis.active_essence_slot.idx = target.closest('li').dataset.idx;

    let _requestData = new FormData();
    _requestData.append('id', globalThis.active_essence_slot.id);
    _requestData.append('slot_type', globalThis.active_essence_slot.slot_type);
    _requestData.append('slot_idx', globalThis.active_essence_slot.idx);

    fetch('/set_active_essence', {
        method: 'POST',
        body: _requestData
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