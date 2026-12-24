/*
    https://www.freecodecamp.org/news/javascript-debounce-example/
*/
export function debounce(callback, wait) {
    let timeout;

    return (...args) => {
        clearTimeout(timeout);

        timeout = window.setTimeout(() => {
            callback(...args);
        }, wait);
    };
}

/*
    @param requestBody dict
    
    @returns list of dict
*/
export function getSearchResults(requestBody) {
    /*
        Flask documentation recommends to use FormData() for simple requests
        and JSON for more complex ones
        
        https://flask.palletsprojects.com/en/stable/patterns/javascript/
    */
    let requestData = new FormData();

    Object.entries(requestBody).forEach(([key, value]) => {
        requestData.append(key, value)
    });

    return fetch('/search_items', {
        method: 'POST',
        body: requestData
    }).then(response => response.json());
}

/*
    @param resultsJSON list of dict
*/
export function renderSearchResults(resultsJSON) {

    const _container = document.getElementById('search-results')

    /* remove all prior search results */
    _container.replaceChildren()

    /* if nothing was returned, do not keep the container visible */
    if (resultsJSON.length === 0) {
        _container.hidden = true;
        return;
    }

    _container.hidden = false;

    const _fragment = document.createDocumentFragment();

    resultsJSON.forEach(item => {

        _fragment.appendChild((() => {

            const _li = document.createElement('li');
            
            _li.dataset.hasTooltip = true;
            _li.dataset.action = 'setActiveItem'
            _li.dataset.itemKind = item.itemtype === 'ESSENCE' ? 'ESSENCE' : 'ITEM';
            _li.dataset.itemInfo = JSON.stringify(item);
            
            _li.textContent = item['itemname'];

            return _li;

        })());
    });

    _container.appendChild(_fragment);
}