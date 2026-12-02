/**
 * Converts text to uppercase in the browser. The button in `index.html`
 * calls `changeUpper()` to replace the contents of the `#entry` textarea in place.
 */
function changeUpper() {
    const textarea = document.getElementById("entry");
    textarea.value = textarea.value.toUpperCase();
}
