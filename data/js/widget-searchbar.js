import {debounce, request} from './api.js'
import {renderSeachResults} from './renderers.js'

document.getElementById('searchbar').addEventListener(
    'keyup',
    debounce((e) => {
        request('/search?term=' + e.target.value)
            .then(data => {
                const _search_res_container = document.getElementById('search-results')
                _search_res_container.replaceChildren()

                if (data.length > 0) {
                    _search_res_container.hidden = false
                    renderSeachResults({
                        containerElement: _search_res_container,
                        itemsList: data
                    });
                } else {
                    _search_res_container.hidden = true
                }
            })
    }, 350)
);