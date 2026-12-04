// The converter page calls this when the user clicks Submit.
// Replace the text in the textarea with its uppercase form.
function changeUpper() {
    let input = document.getElementById("entry").value;
    document.getElementById("entry").value = input.toUpperCase();
}
