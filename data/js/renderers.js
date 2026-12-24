/*
    =====================
    TOOLTIP
    =====================
*/

export function renderTooltip({ttElement, ttSkeleton, itemdata}) {
    ttElement.innerHTML = ttSkeleton.innerHTML;

    /* the .tt-item-border will be hidden anyway for items which are not essences */
    ttElement.querySelector('.tt-item-border').src = `${STATIC_URL}/helper-imgs/essence_BASIC-border.png`
    ttElement.querySelector('.tt-item-icon').src = `${STATIC_URL}/final-imgs/${itemdata.itemicon}.png`

    ttElement.querySelector('.tt-item-name').textContent = itemdata.itemname
    ttElement.querySelector('.tt-item-name').className = 'tt-item-name tt-item-quality-' + itemdata.itemquality

    ttElement.querySelector('.tt-item-level').textContent = itemdata.itemlevel

    ttElement.querySelector('.tt-item-type').textContent = itemdata.itemtype_display

    ttElement.querySelector(':scope > div > .tt-item-stats').replaceChildren()
    ttElement.querySelector(':scope > div > .tt-item-stats').append((() => {
        const _stats_ul_fragment = document.createDocumentFragment();

        for (const [stat_name, stat_value] of Object.entries(itemdata.itemstats)) {
            const _stat_li = document.createElement('li');
            if (stat_value < 0) {
                _stat_li.textContent = `${stat_value.toLocaleString()} ${stat_name}`
            } else {
                _stat_li.textContent = `+${stat_value.toLocaleString()} ${stat_name}`
            }
            _stats_ul_fragment.append(_stat_li)
        }

        return _stats_ul_fragment;
    })());

    if (Object.keys(itemdata.itemessences).length > 0) {
        renderTooltipEssences({
            tooltip_element: ttElement,
            essencesData: itemdata.itemessences
        });
    }
}

export function renderTooltipEssences({tooltip_element, essencesData}) {

    const _essence_template = document.getElementById('single-essence-template');

    const _fragment = document.createDocumentFragment();

    Object.keys(essencesData).forEach(essence_type => {

        essencesData[essence_type].forEach((single_essence, i) => {

            const _essence_li = _essence_template.content.cloneNode(true).querySelector('li');

            _essence_li.querySelector('[data-action="removeSlottedEssence"]').src = `${STATIC_URL}/helper-imgs/close.svg`;

            if (tooltip_element.id == 'item-tooltip') {
                _essence_li.querySelector('.essence-close').remove();
            }

            _essence_li.dataset.slot = essence_type;
            _essence_li.dataset.idx = i;

            if (single_essence === null) {
                _essence_li.classList.add('essence-default');
                _essence_li.querySelector('.tt-item-border').src = `${STATIC_URL}/helper-imgs/essence_${essence_type}-border.png`;
                _essence_li.querySelector('.tt-item-icon').src = `${STATIC_URL}/helper-imgs/essence_${essence_type}.png`;
                _essence_li.querySelector('.tt-item-name').textContent = `${essence_type} ESSENCE`;
                
                _fragment.appendChild(_essence_li);

                return
            }

            /* same as rendering a regular item */
            _essence_li.querySelector('.tt-item-border').src = `${STATIC_URL}/helper-imgs/essence_${essence_type}-border.png`;
            _essence_li.querySelector('.tt-item-icon').src = `${STATIC_URL}/final-imgs/${single_essence.itemicon}.png`
            
            _essence_li.querySelector('.tt-item-name').textContent = single_essence.itemname
            _essence_li.querySelector('.tt-item-name').classList.add(`tt-item-quality-${single_essence.itemquality}`);

            _essence_li.querySelector(':scope > div > .tt-item-stats').append((() => {
                const _stats_ul_fragment = document.createDocumentFragment();

                for (const [stat_name, stat_value] of Object.entries(single_essence.itemstats)) {
                    const _stat_li = document.createElement('li')
                    if (stat_value < 0) {
                        _stat_li.textContent = `${stat_value.toLocaleString()} ${stat_name}`
                    } else {
                        _stat_li.textContent = `+${stat_value.toLocaleString()} ${stat_name}`
                    }
                    _stats_ul_fragment.append(_stat_li)
                }

                return _stats_ul_fragment;
            })());

            _fragment.appendChild(_essence_li);
        })
    });

    tooltip_element.querySelector('.tt-item-essences').appendChild(_fragment);
}