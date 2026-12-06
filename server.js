const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { execFile } = require("node:child_process");

const root = __dirname;
const partsDir = path.join(root, "parts");
const srcDir = path.join(root, "src");
const distDir = path.join(root, "dist");
const shellPath = path.join(root, "shell.html");
const buildScript = path.join(root, "build.js");
const PORT = Number(process.env.PORT || 8765);

const clients = new Set();

const LIVE_RELOAD_SNIPPET = `
<script>
(function () {
  var key = '__ebook_hot_scroll:' + location.pathname;
  var saved = sessionStorage.getItem(key);
  if (saved && !location.hash) {
    sessionStorage.removeItem(key);
    requestAnimationFrame(function () { window.scrollTo(0, Number(saved) || 0); });
  }
  var es = new EventSource('/__reload');
  es.onmessage = function (e) {
    if (e.data === 'reload') {
      sessionStorage.setItem(key, String(window.scrollY));
      location.reload();
    }
  };
})();
</script>
`;

function broadcastReload() {
  for (const res of clients) {
    try {
      res.write("data: reload\n\n");
    } catch {
      clients.delete(res);
    }
  }
}

let buildTimer = null;
let lastBroadcast = 0;

function triggerBuildAndReload(reason) {
  clearTimeout(buildTimer);
  buildTimer = setTimeout(() => {
    execFile(process.execPath, [buildScript], { cwd: root }, (err, stdout, stderr) => {
      if (err) {
        console.error(`[watch:${reason}] build error:`, stderr || err.message);
        return;
      }
      console.log(`[watch:${reason}] ${stdout.trim()}`);
      lastBroadcast = Date.now();
      broadcastReload();
    });
  }, 150);
}

let distTimer = null;
function triggerReloadOnly() {
  if (Date.now() - lastBroadcast < 400) return;
  clearTimeout(distTimer);
  distTimer = setTimeout(() => {
    lastBroadcast = Date.now();
    console.log("[watch:dist] dist/ updated -> reloading connected browsers");
    broadcastReload();
  }, 150);
}

fs.mkdirSync(partsDir, { recursive: true });
fs.mkdirSync(srcDir, { recursive: true });
fs.mkdirSync(distDir, { recursive: true });

fs.watch(partsDir, (_evt, file) => {
  if (file && file.endsWith(".html")) triggerBuildAndReload(file);
});

fs.watch(srcDir, (_evt, file) => {
  if (file && file.endsWith(".css")) triggerBuildAndReload(file);
});

fs.watch(shellPath, () => {
  triggerBuildAndReload("shell.html");
});

fs.watch(distDir, (_evt, file) => {
  if (file && (file.endsWith(".html") || file.endsWith(".css") || file.endsWith(".json"))) triggerReloadOnly();
});

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
};

const server = http.createServer((req, res) => {
  const rawPath = (req.url || "/").split("?")[0];

  if (rawPath === "/__reload") {
    res.writeHead(200, {
      "Content-Type": "text/event-stream",
      "Cache-Control": "no-cache",
      Connection: "keep-alive",
    });
    res.write("retry: 1000\n\n");
    clients.add(res);
    req.on("close", () => clients.delete(res));
    return;
  }

  const targetName = rawPath === "/" || rawPath === "/ebook-90-days.html" ? "index.html" : rawPath.replace(/^\/+/, "");
  const safePath = path.resolve(distDir, targetName);
  const ext = path.extname(safePath);

  if (!safePath.startsWith(distDir + path.sep) || !MIME[ext]) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not found");
    return;
  }

  if (!fs.existsSync(safePath)) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end(`Asset not built yet: ${targetName}`);
    return;
  }

  if (ext === ".html") {
    const html = fs.readFileSync(safePath, "utf8");
    const injected = html.replace("</body>", `${LIVE_RELOAD_SNIPPET}\n</body>`);
    res.writeHead(200, {
      "Content-Type": MIME[ext],
      "Cache-Control": "no-store",
    });
    res.end(injected);
    return;
  }

  res.writeHead(200, {
    "Content-Type": MIME[ext],
    "Cache-Control": "no-store",
  });
  res.end(fs.readFileSync(safePath));
});

setInterval(() => {
  for (const res of clients) {
    try {
      res.write(": ping\n\n");
    } catch {
      clients.delete(res);
    }
  }
}, 25000);

server.listen(PORT, "127.0.0.1", () => {
  console.log(`GitHub-Pages-ready live-reload server running at http://127.0.0.1:${PORT}/`);
});
