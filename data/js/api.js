/* https://www.freecodecamp.org/news/javascript-debounce-example/ */

export function debounce(callback, wait) {
    let timeout;

    return (...args) => {
        clearTimeout(timeout);

        timeout = window.setTimeout(() => {
            callback(...args);
        }, wait);
    };
}

export async function request(url) {
    const response = await fetch(url, {
        headers: {
            "Content-Type": "application/json"
        }
    });

    return response.json();
}