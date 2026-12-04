/**
 * @file Runs the uppercase converter in the browser. The Submit button in
 * `index.html` calls `changeUpper`, which reads and updates the page's textarea.
 */

/** Replaces the current text in the `entry` textarea with its uppercase form. */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
