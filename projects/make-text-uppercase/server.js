/** @file Starts the converter's HTTP server on port 3000 when run with `npm start`. */
const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

// Serve the converter page for requests that reach this fallback.
app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname, 'express', 'index.html'));
});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
