/**
 * Serve the uppercase converter on port 3000. Run `npm start` from the
 * project directory so Express can resolve the relative `express` asset
 * directory. Open `http://localhost:3000/` so the page's relative asset URLs
 * resolve at the site root. Requests that fall through the static middleware
 * receive `express/index.html`, which loads `script.js` to convert the text
 * in the browser.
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
