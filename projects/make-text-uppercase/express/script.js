/** Expose the case converter's button handler to `index.html`. */

/** Replace the text in the entry field with its uppercase form. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
