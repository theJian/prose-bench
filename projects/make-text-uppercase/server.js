/**
 * @file Serves the uppercase converter page and its assets on port 3000.
 * Run `npm start` to start the server. The page loads `script.js` to convert
 * text in the browser.
 */

const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

// Requests that the static middleware leaves unhandled get the converter page.
app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname + '/express/index.html'));

});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
