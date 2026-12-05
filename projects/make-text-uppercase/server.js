/** Running this script starts the HTTP server for the text case converter. */
const http = require('http');
const express = require('express');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static("express"));

// Serve the converter page when the static middleware hasn't handled the request.
app.use('/', function(req, res) {
    res.sendFile(path.join(__dirname + '/express/index.html'));
});

const server = http.createServer(app);
const port = 3000;

server.listen(port);
console.debug('Server listening on port ' + port);
