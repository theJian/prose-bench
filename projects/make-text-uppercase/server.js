/**
 * Serve the text converter on port 3000. Run from this project directory so
 * Express can find the static files under `express/`. Requests that reach the
 * fallback handler receive `express/index.html`. The page converts text in
 * the browser.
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
