/** @file Connects the converter page's Submit button to `changeUpper()`. */

/** Replaces the text in the `entry` textarea with its uppercase equivalent. */
function changeUpper() {
    const entry = document.getElementById("entry");
    entry.value = entry.value.toUpperCase();
}
