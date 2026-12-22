/*
    =====================
    SEARCH RESULTS
    =====================
*/

export function renderSeachResults({containerElement, itemsList}) {
    const _fragment = document.createDocumentFragment();

    itemsList.forEach(item => {
        _fragment.appendChild((() => {
            const _li = document.createElement('li')

            _li.dataset.hasTooltip = true
            _li.dataset.itemInfo = JSON.stringify(item)
            _li.textContent = item['itemname']

            return _li;
        })());
    })

    containerElement.replaceChildren(_fragment);
}

/*
    =====================
    TOOLTIP
    =====================
*/

export function renderTooltip({ttElement, ttSkeleton, itemdata}) {
    /* the .tt-item-border will be hidden anyway for items which are not essences */
    ttElement.querySelector('.tt-item-border').src = `https://lotro-csp-icons.pages.dev/helper-imgs/essence_BASIC-border.png`
    ttElement.querySelector('.tt-item-icon').src = `https://lotro-csp-icons.pages.dev/final-imgs/${itemdata.itemicon}.png`

    ttElement.querySelector('.tt-item-name').textContent = itemdata.itemname
    ttElement.querySelector('.tt-item-name').className = 'tt-item-name tt-item-quality-' + itemdata.itemquality

    ttElement.querySelector('.tt-item-level').textContent = itemdata.itemlevel

    ttElement.querySelector('.tt-item-type').textContent = itemdata.itemtype

    ttElement.querySelector('.tt-item-stats').replaceChildren()
    ttElement.querySelector('.tt-item-stats').append((() => {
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

    ttElement.querySelector('.tt-item-essences').replaceChildren()

    if (Object.keys(itemdata.itemessences).length > 0) {
        renderTooltipEssences({
            tooltip_element: ttElement,
            ttSkeleton: ttSkeleton,
            essencesData: itemdata.itemessences
        });
    }
}

export function renderTooltipEssences({tooltip_element, ttSkeleton, essencesData}) {

    const _fragment = document.createDocumentFragment()

    Object.keys(essencesData).forEach(essence_type => {

        essencesData[essence_type].forEach(single_essence => {

            const _essence_li = document.createElement('li');

            _essence_li.innerHTML = ttSkeleton.innerHTML;
            _essence_li.querySelector('.tt-item-meta').remove();
            _essence_li.querySelector('.tt-item-essences').remove();

            if (single_essence === null) {
                _essence_li.classList.add('essence-default');
                _essence_li.querySelector('.tt-item-border').src = `https://lotro-csp-icons.pages.dev/helper-imgs/essence_${essence_type}-border.png`;
                _essence_li.querySelector('.tt-item-icon').src = `https://lotro-csp-icons.pages.dev/helper-imgs/essence_${essence_type}.png`;
                _essence_li.querySelector('.tt-item-name').textContent = `${essence_type} ESSENCE`;
                
                _fragment.appendChild(_essence_li);

                return
            }

            /* same as rendering a regular item */
            _essence_li.querySelector('.tt-item-border').src = `https://lotro-csp-icons.pages.dev/helper-imgs/essence_${essence_type}-border.png`;
            _essence_li.querySelector('.tt-item-icon').src = `https://lotro-csp-icons.pages.dev/final-imgs/${single_essence.itemicon}.png`
            
            _essence_li.querySelector('.tt-item-name').textContent = single_essence.itemname
            _essence_li.querySelector('.tt-item-name').className = 'tt-item-name tt-item-quality-' + single_essence.itemquality

            _essence_li.querySelector('.tt-item-stats').replaceChildren()
            _essence_li.querySelector('.tt-item-stats').append((() => {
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