/**
 * Uppercases the `#entry` textarea's value in the browser. The Submit button
 * in `index.html` calls the global `changeUpper()` function on click.
 */
function changeUpper() {
    const entry = document.getElementById("entry");
    entry.value = entry.value.toUpperCase();
}
