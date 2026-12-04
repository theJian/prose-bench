/** @file Provides `changeUpper` for the converter page's Submit button. */

/** Replace the contents of the `entry` textarea with their uppercase form. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
