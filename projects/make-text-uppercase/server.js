/**
 * @file Starts the Express server for the uppercase converter on port 3000.
 * Static assets come from the `express` directory relative to the working
 * directory. Requests that reach the fallback receive `express/index.html`
 * from this project's directory.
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
