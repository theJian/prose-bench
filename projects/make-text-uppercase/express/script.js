/*
 * Provides the global changeUpper() handler for the Submit button in index.html.
 * It reads the #entry textarea and replaces its value with uppercase text in
 * the browser.
 */

function changeUpper() {
    const entryTextarea = document.getElementById("entry");
    entryTextarea.value = entryTextarea.value.toUpperCase();
}
