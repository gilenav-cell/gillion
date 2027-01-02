// Test relay with two doors. Port P: the full store. Port P+1: like HiveMQ on 2 Jan, the first N connections reach a machine that stores nothing of it.
const mk = require('aedes'), full = mk(), empty = mk(); const { WebSocketServer, createWebSocketStream } = require('ws');
const P = +process.argv[2], N = +process.argv[3]; let n = 0;
new WebSocketServer({ port: P }).on('connection', s => full.handle(createWebSocketStream(s)));
new WebSocketServer({ port: P + 1 }).on('connection', s => { const bad = process.argv[4] === 'after' ? n++ >= N : n++ < N; (bad ? empty : full).handle(createWebSocketStream(s)); });
