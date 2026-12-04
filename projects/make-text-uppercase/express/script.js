/**
 * Replaces the text in the `entry` textarea with its uppercase equivalent.
 * The converter page calls this when the user clicks Submit.
 */
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
