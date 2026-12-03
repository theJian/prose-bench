/** The converter page calls `changeUpper()` when the user clicks Submit. */

/** Replace the text in the `entry` textarea with its uppercase form. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
