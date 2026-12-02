/*
 * Serves the uppercase converter at http://localhost:3000. Express serves files
 * from express/ and falls back to express/index.html, including for missing
 * assets. On Submit, express/script.js uppercases the textarea contents in the
 * browser.
 *
 * Run npm install and npm start from this directory. Express resolves the
 * static file root relative to the server's working directory.
 */
const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname + '/express/index.html'));

});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
