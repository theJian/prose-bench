/**
 * Serves the case converter page and its assets on port 3000.
 * `express/index.html` loads `express/script.js` to convert text in the browser.
 *
 * Run `npm start` from this directory so Express can find the `express/` assets
 * relative to the working directory.
 */
const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

// Unmatched requests, including missing asset URLs, receive index.html
// from the express directory next to this file.
app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname + '/express/index.html'));
});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
