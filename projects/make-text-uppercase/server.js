/**
 * Serves the uppercase converter page and its assets. From this project
 * directory, run `npm install` for first-time setup, then run `npm start`
 * and open http://localhost:3000.
 *
 * Express looks for static files in `express/` relative to the working
 * directory. Requests that reach the fallback receive `express/index.html`
 * relative to this file. Open the root URL so the page's relative script and
 * stylesheet URLs resolve to the static files. At a nested URL ending in
 * `/`, the browser looks for them under that URL and can receive the fallback
 * page again. The page calls `changeUpper()` in `express/script.js` to convert
 * text in the browser.
 */
const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname, 'express', 'index.html'));
});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
