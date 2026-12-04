/** @file Provides `changeUpper` for the converter page's Submit button. */

/** Replace the text in the `entry` textarea with its uppercase equivalent. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
