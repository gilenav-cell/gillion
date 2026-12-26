// Test helper: a TCP proxy that makes a relay slow to connect. node slowproxy.js <listen port> <target port> <delay ms>
const net = require('net');
const [lp, tp, ms] = process.argv.slice(2).map(Number);
net.createServer(sock => {
  const buf = []; let up = null;
  sock.on('data', d => { if (up) up.write(d); else buf.push(d); });
  sock.on('error', () => {}); sock.on('close', () => { if (up) up.destroy(); });
  setTimeout(() => {
    up = net.connect(tp, '127.0.0.1', () => { buf.forEach(d => up.write(d)); buf.length = 0; });
    up.on('data', d => sock.write(d)); up.on('error', () => sock.destroy()); up.on('close', () => sock.destroy());
  }, ms);
}).listen(lp, '127.0.0.1', () => console.log('slow proxy up'));
