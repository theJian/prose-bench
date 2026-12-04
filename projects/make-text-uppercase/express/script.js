/** @file Provides `changeUpper`, the converter page's Submit button handler. */

/** Replace the current text in the `entry` textarea with its uppercase form. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
