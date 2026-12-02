/**
 * Convert the text in index.html to uppercase in the browser.
 * The Submit button calls `changeUpper()` to update `#entry` in place.
 */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
