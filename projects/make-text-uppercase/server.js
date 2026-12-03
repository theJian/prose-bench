/*
 * Serves the text converter at http://localhost:3000. Run npm start from the
 * project directory. Express first looks for files in express/ relative to the
 * working directory. Requests that fall through, including requests for missing
 * assets, receive express/index.html from this server file's directory.
 * The browser handles text conversion.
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
