import { spawn } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createInterface } from 'node:readline';
import { setTimeout as delay } from 'node:timers/promises';

const profile = join(import.meta.dirname, 'Profile');
const port = 19327;
const endpoint = 'http://127.0.0.1:' + port;
const chrome = join(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe');

async function healthy() {
  let response;
  try {
    response = await fetch(endpoint + '/json/version', {signal: AbortSignal.timeout(1200), redirect:'error'});
  } catch (error) {
    if (error.cause?.code === 'ECONNREFUSED') return false;
    throw error;
  }
  const url = new URL((await response.json()).webSocketDebuggerUrl);
  if (url.origin !== 'ws://127.0.0.1:' + port) throw Error('Unexpected debugger address');
  const socket = new WebSocket(url);
  try {
    const args = await new Promise((resolve, reject) => {
      socket.onopen = () => socket.send(JSON.stringify({id:1, method:'Browser.getBrowserCommandLine'}));
      socket.onmessage = ({data}) => resolve(JSON.parse(data).result?.arguments);
      socket.onerror = () => reject(Error('Debugger connection failed'));
      setTimeout(() => reject(Error('Debugger timed out')), 1800).unref();
    });
    if (!args?.includes('--user-data-dir=' + profile)) throw Error('Port 19327 belongs to another browser');
    return true;
  } finally { socket.close(); }
}

async function ensureChrome() {
  const marker = join(import.meta.dirname, 'manual.pid');
  if (existsSync(marker)) {
    const pid = Number(readFileSync(marker, 'utf8'));
    try {
      process.kill(pid, 0);
      throw Error('Manual sign-in active. Close dedicated Chrome before reconnecting.');
    } catch (error) {
      if (error.code !== 'ESRCH') throw error;
    }
  }
  if (await healthy()) return;
  const child = spawn(chrome, ['--user-data-dir=' + profile, '--remote-debugging-port=' + port,
    '--remote-debugging-address=127.0.0.1', '--enable-automation', '--no-first-run',
    '--disable-backgrounding-occluded-windows', '--disable-renderer-backgrounding',
    '--disable-background-timer-throttling', '--no-default-browser-check', '--disable-background-mode', 'about:blank'],
    {detached:true, stdio:'ignore'});
  await new Promise((resolve,reject) => {child.once('spawn',resolve); child.once('error',reject)});
  child.unref();
  for (let i=0; i<100; i++) {
    await delay(120);
    if (await healthy()) return;
    if (child.exitCode !== null && child.exitCode !== 0) throw Error('Chrome exited ' + child.exitCode);
  }
  throw Error('Codex Chrome did not become ready within 12 seconds');
}

const mode = process.argv[2];
if (mode === 'mcp' || mode === 'playwright') {
  const args = mode === 'playwright'
    ? [join(import.meta.dirname, 'node_modules/@playwright/mcp/cli.js'),
       '--cdp-endpoint', endpoint, '--snapshot-mode', 'none', '--codegen', 'none']
    : [...process.argv.slice(3), '--browserUrl=' + endpoint];
  // Forward discovery immediately. Only actual tool calls need a live browser.
  const server = spawn(process.execPath, args,
    {stdio:['pipe','inherit','inherit'],windowsHide:true});
  server.on('exit', code => process.exit(code ?? 1));
  const lines = createInterface({input:process.stdin});
  for await (const line of lines) {
    const request = JSON.parse(line);
    if (request.method === 'tools/call') {
      try { await ensureChrome(); }
      catch (error) {
        console.log(JSON.stringify({jsonrpc:'2.0',id:request.id,error:{code:-32000,message:error.message}}));
        continue;
      }
    }
    server.stdin.write(line + '\n');
  }
  server.stdin.end();
} else {
  await ensureChrome();
  console.log(endpoint);
}
