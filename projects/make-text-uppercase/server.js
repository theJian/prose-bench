/**
 * @file Serves the uppercase converter from the `express` directory on port 3000.
 * Start it with `npm start` from this directory so Express can find the assets.
 * Requests that reach the fallback handler receive `express/index.html`.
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
