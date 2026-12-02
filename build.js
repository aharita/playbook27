const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const hljs = require("highlight.js");

const root = __dirname;
const shellPath = path.join(root, "shell.html");
const cssInputPath = path.join(root, "src", "styles.css");
const partsDir = path.join(root, "parts");
const outDir = path.join(root, "dist");
const cssOutputPath = path.join(outDir, "styles.css");

function decodeHtmlEntities(str) {
  return str
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&amp;/g, "&");
}

function inferLanguage(codeAttrs, precedingHtml) {
  const explicit = codeAttrs.match(/language-([a-z0-9_-]+)/i);
  if (explicit && hljs.getLanguage(explicit[1])) return explicit[1];

  const capMatch = precedingHtml.match(/<p[^>]*class="[^"]*code-caption[^"]*"[^>]*>([\s\S]*?)<\/p>\s*$/i);
  const hint = capMatch ? capMatch[1].toLowerCase() : "";
  if (hint.includes("python") || hint.includes(".py")) return "python";
  if (hint.includes(".ts") || hint.includes("typescript")) return "typescript";
  if (hint.includes(".js") || hint.includes("javascript")) return "javascript";
  if (hint.includes(".yml") || hint.includes(".yaml") || hint.includes("workflow")) return "yaml";
  if (hint.includes(".sql") || hint.includes("postgres")) return "sql";
  if (hint.includes(".go") || hint.includes("golang")) return "go";
  if (hint.includes(".md") || hint.includes("spec.md") || hint.includes("agents.md")) return "markdown";
  if (hint.includes(".json") || hint.includes("schema")) return "json";
  if (hint.includes("bash") || hint.includes(".sh")) return "bash";
  return null;
}

function highlightCodeBlocks(articleHtml) {
  return articleHtml.replace(
    /<pre([^>]*class="[^"]*book-code[^"]*"[^>]*)><code([^>]*)>([\s\S]*?)<\/code><\/pre>/g,
    (fullMatch, preAttrs, codeAttrs, rawInner, offset) => {
      const before = articleHtml.slice(Math.max(0, offset - 350), offset);
      const lang = inferLanguage(codeAttrs, before);
      const decoded = decodeHtmlEntities(rawInner);
      const result = lang
        ? hljs.highlight(decoded, { language: lang, ignoreIllegals: true })
        : hljs.highlightAuto(decoded, ["typescript", "python", "sql", "yaml", "json", "bash", "markdown"]);
      const detectedLang = lang || result.language || "plaintext";
      return `<pre${preAttrs} data-lang="${detectedLang}"><code class="hljs language-${detectedLang}">${result.value}</code></pre>`;
    }
  );
}

fs.mkdirSync(partsDir, { recursive: true });
fs.mkdirSync(outDir, { recursive: true });

const PART_META = {
  1: { title: "Part I · AI-Native Engineering & PR-Guard", range: "Days 1–10", start: 1, end: 10 },
  2: { title: "Part II · Storage, Replication & Sharding", range: "Days 11–20", start: 11, end: 20 },
  3: { title: "Part III · Transactions, Async Reliability & Stateful Design", range: "Days 21–30", start: 21, end: 30 },
  4: { title: "Part IV · Classic Architectures & Trees Mastery", range: "Days 31–40", start: 31, end: 40 },
  5: { title: "Part V · AI Architectures & Graph Algorithms", range: "Days 41–50", start: 41, end: 50 },
  6: { title: "Part VI · AI Coding, Code Review, Intervals & Heaps", range: "Days 51–60", start: 51, end: 60 },
  7: { title: "Part VII · Binary Search, Stacks, DP & Practical Coding", range: "Days 61–70", start: 61, end: 70 },
  8: { title: "Part VIII · Flattened Orgs, Metrics & High-Leverage EM", range: "Days 71–80", start: 71, end: 80 },
  9: { title: "Part IX · Executive Stories, Hiring & Calibration Mocks", range: "Days 81–90", start: 81, end: 90 }
};

function pad2(n) {
  return String(n).padStart(2, "0");
}

function naturalSort(a, b) {
  return a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });
}

const partFiles = fs
  .readdirSync(partsDir)
  .filter((f) => f.endsWith(".html"))
  .sort(naturalSort);

const errors = [];
const days = [];
let totalProseWords = 0;
let totalCodeLines = 0;
let totalSvgs = 0;

for (const file of partFiles) {
  const fullPath = path.join(partsDir, file);
  const html = fs.readFileSync(fullPath, "utf8").trim();

  if (/<details\b|<summary\b/i.test(html)) {
    errors.push(`${file}: Forbidden collapsible <details>/<summary> found.`);
  }
  if (/\\\$|\$O\(|\\times|\\ll|\\cdot/.test(html)) {
    errors.push(`${file}: Raw LaTeX/escaped-dollar leak found in HTML.`);
  }

  const dayRegex = /<article\b([^>]*)>([\s\S]*?)<\/article>/g;
  let match;
  let foundInFile = 0;

  while ((match = dayRegex.exec(html)) !== null) {
    foundInFile++;
    const attrs = match[1];
    const body = match[2];
    const fullArticle = match[0];

    const idMatch = attrs.match(/\bid="(day-(\d+))"/);
    const navMatch = attrs.match(/\bdata-nav="([^"]+)"/);
    const partMatch = attrs.match(/\bdata-part="(\d+)"/);
    const timeMatch = attrs.match(/\bdata-time="([^"]+)"/);

    if (!idMatch || !navMatch) {
      errors.push(`${file}: <article> missing id="day-N" or data-nav="..."`);
      continue;
    }

    const dayNum = Number(idMatch[2]);
    const label = navMatch[1];
    const partNum = partMatch ? Number(partMatch[1]) : Math.ceil(dayNum / 10);
    const readTime = timeMatch ? timeMatch[1] : "~50 min";

    if (!/\btabindex="-1"/.test(attrs)) {
      errors.push(`${file} (day-${dayNum}): missing tabindex="-1" on <article>.`);
    }
    if (!new RegExp(`data-day="${dayNum}"`).test(body)) {
      errors.push(`${file} (day-${dayNum}): missing completion checkbox with data-day="${dayNum}".`);
    }

    const codeBlocks = [...body.matchAll(/<pre[^>]*><code[^>]*>([\s\S]*?)<\/code><\/pre>/gi)];
    const codeLines = codeBlocks.reduce((acc, m) => acc + m[1].trim().split("\n").length, 0);

    const proseOnly = body
      .replace(/<svg[\s\S]*?<\/svg>/gi, " ")
      .replace(/<pre[\s\S]*?<\/pre>/gi, " ")
      .replace(/<[^>]+>/g, " ")
      .replace(/&[a-z#0-9]+;/gi, " ")
      .replace(/\s+/g, " ")
      .trim();
    const proseWords = proseOnly ? proseOnly.split(" ").length : 0;
    const svgs = (body.match(/<svg\b/gi) || []).length;

    totalProseWords += proseWords;
    totalCodeLines += codeLines;
    totalSvgs += svgs;

    // Strip bottom border-b from article since each day lives on its own page, and highlight code blocks at build time
    const pageArticle = highlightCodeBlocks(
      fullArticle.replace(/\s*pb-16 border-b border-\[var\(--border\)\]/g, "")
    );

    days.push({
      dayNum,
      slug: `day-${pad2(dayNum)}.html`,
      label,
      partNum,
      readTime,
      proseWords,
      codeLines,
      svgs,
      html: pageArticle
    });
  }

  if (foundInFile === 0) {
    errors.push(`${file}: Contains no <article id="day-N"> elements.`);
  }
}

days.sort((a, b) => a.dayNum - b.dayNum);

if (errors.length > 0) {
  console.error("BUILD VALIDATION FAILED:");
  for (const e of errors) console.error("  -", e);
  process.exit(1);
}

const totalDays = days.length;
const buildStatus =
  totalDays === 0
    ? "0 of 90 days built"
    : totalDays === 90
      ? "Complete 90-Day Edition"
      : `Days 1–${totalDays} of 90 built`;

const shell = fs.readFileSync(shellPath, "utf8");

function buildSidebar(activeKey) {
  const items = [];
  const homeCurrent = activeKey === "index" ? ' aria-current="page"' : "";
  items.push(
    `<a href="./index.html"${homeCurrent} class="toc-link block py-1.5 px-2.5 rounded-r-md text-xs text-[var(--muted-foreground)] hover:text-[var(--foreground)] no-underline truncate">Book Cover &amp; Contents</a>`
  );

  let lastPart = null;
  for (const d of days) {
    if (lastPart !== d.partNum && PART_META[d.partNum]) {
      lastPart = d.partNum;
      items.push(
        `<p class="pt-3 pb-1 px-2.5 text-[11px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">${PART_META[d.partNum].title}</p>`
      );
    }
    const currentAttr = activeKey === d.slug ? ' aria-current="page"' : "";
    items.push(
      `<a href="./${d.slug}" data-day-link="${d.dayNum}"${currentAttr} class="toc-link block py-1.5 px-2.5 rounded-r-md text-xs text-[var(--muted-foreground)] hover:text-[var(--foreground)] no-underline truncate">${d.label}</a>`
    );
  }
  return items.join("\n");
}

function renderPage({ title, activeKey, mobileRightNav, content, pagination }) {
  return shell
    .replace("<!-- {{PAGE_TITLE}} -->", title)
    .replaceAll("<!-- {{BUILD_STATUS}} -->", buildStatus)
    .replaceAll("<!-- {{TOTAL_BUILT}} -->", String(totalDays))
    .replace("<!-- {{MOBILE_RIGHT_NAV}} -->", mobileRightNav)
    .replace("<!-- {{SIDEBAR_NAV}} -->", buildSidebar(activeKey))
    .replace("<!-- {{PAGE_CONTENT}} -->", content)
    .replace("<!-- {{PAGE_PAGINATION}} -->", pagination);
}

// Clean old single-page file if present so dist/ stays tidy
const legacyPath = path.join(outDir, "ebook-90-days.html");
if (fs.existsSync(legacyPath)) fs.unlinkSync(legacyPath);

// 1. Build Cover & Table of Contents page (dist/index.html)
const byPart = new Map();
for (const d of days) {
  if (!byPart.has(d.partNum)) byPart.set(d.partNum, []);
  byPart.get(d.partNum).push(d);
}

const partSections = Object.entries(PART_META).map(([pKey, meta]) => {
  const pNum = Number(pKey);
  const partDays = byPart.get(pNum) || [];

  if (partDays.length === 0) {
    return `
      <section class="space-y-1.5 py-4 border-b border-[var(--card-border)] opacity-65">
        <div class="flex items-baseline justify-between gap-4">
          <h3 class="text-base font-semibold text-[var(--foreground)]">${meta.title}</h3>
          <span class="text-xs font-mono text-[var(--muted-foreground)] shrink-0">${meta.range} · Upcoming</span>
        </div>
      </section>`;
  }

  const rows = partDays
    .map(
      (d) => `
        <li class="py-3 flex items-baseline justify-between gap-4">
          <a href="./${d.slug}" data-day-link="${d.dayNum}" class="toc-row-link font-medium text-[var(--foreground)] hover:text-[var(--primary)] no-underline">
            ${d.label}
          </a>
          <span class="text-xs font-mono text-[var(--muted-foreground)] shrink-0">${d.readTime}</span>
        </li>`
    )
    .join("\n");

  const suffix = partDays.length < 10 ? ` · ${partDays.length}/10 built` : " · Complete";

  return `
    <section class="space-y-3 pt-4">
      <div class="flex items-baseline justify-between gap-4">
        <h3 class="part-heading font-bold">${meta.title}</h3>
        <span class="text-xs font-mono text-[var(--primary)] shrink-0">${meta.range}${suffix}</span>
      </div>
      <ol class="divide-y divide-[var(--card-border)] border-y border-[var(--border)] text-base">
        ${rows}
      </ol>
    </section>`;
});

const coverContent = `
  <header class="space-y-6 pb-8 border-b border-[var(--border)]">
    <p class="text-sm font-medium text-[var(--primary)]">
      90-Day Self-Contained Study eBook · ${buildStatus}
    </p>
    <h1 class="book-title font-bold">The 2027 Technical Generalist</h1>
    <p class="measure text-lg text-[var(--muted-foreground)]">
      A sequential, one-day-per-page study eBook for Engineering Managers who remain strong Software Engineers. Everything you need lives right on each page—executive summary, visual diagrams, architecture trade-offs, and worked code—with optional reference links if you choose to go deeper.
    </p>
    <div class="pt-2 space-y-3 max-w-md">
      <div class="flex items-center justify-between text-xs text-[var(--muted-foreground)]">
        <span>Overall Book Progress</span>
        <span data-progress-count class="font-mono font-semibold tabular-nums text-[var(--primary)]">0 / 90</span>
      </div>
      <progress data-progress-bar class="book-progress" value="0" max="90" aria-label="Overall 90-day eBook progress">0%</progress>
      <div class="pt-1">
        <a data-continue-link href="./day-01.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-[var(--primary)] text-[var(--primary-foreground)] text-sm font-semibold no-underline hover:opacity-90">
          Start Day 1 →
        </a>
      </div>
    </div>
  </header>

  <div class="space-y-6">
    <h2 class="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">Table of Contents (9 Parts · 90 Daily Chapters)</h2>
    ${partSections.join("\n")}
  </div>
`;

const indexHtml = renderPage({
  title: "The 2027 Technical Generalist — 90-Day Study eBook",
  activeKey: "index",
  mobileRightNav: `<a data-continue-link href="./day-01.html" class="text-[var(--primary)] hover:underline whitespace-nowrap">Start Day 1 →</a>`,
  content: coverContent,
  pagination: ""
});
fs.writeFileSync(path.join(outDir, "index.html"), indexHtml, "utf8");

// 2. Build One Dedicated Page Per Day (dist/day-01.html .. dist/day-NN.html)
for (let i = 0; i < days.length; i++) {
  const d = days[i];
  const prev = i > 0 ? days[i - 1] : null;
  const next = i < days.length - 1 ? days[i + 1] : null;

  const prevHtml = prev
    ? `<a href="./${prev.slug}" class="group flex flex-col gap-0.5 p-4 rounded-xl border border-[var(--border)] bg-[var(--card)] no-underline hover:border-[var(--primary)]">
         <span class="text-xs text-[var(--muted-foreground)]">← Previous</span>
         <span class="text-sm font-semibold text-[var(--foreground)] group-hover:text-[var(--primary)]">${prev.label}</span>
       </a>`
    : `<a href="./index.html" class="group flex flex-col gap-0.5 p-4 rounded-xl border border-[var(--border)] bg-[var(--card)] no-underline hover:border-[var(--primary)]">
         <span class="text-xs text-[var(--muted-foreground)]">← Back</span>
         <span class="text-sm font-semibold text-[var(--foreground)] group-hover:text-[var(--primary)]">Book Cover &amp; Contents</span>
       </a>`;

  const nextHtml = next
    ? `<a href="./${next.slug}" class="group flex flex-col items-end text-end gap-0.5 p-4 rounded-xl border border-[var(--border)] bg-[var(--card)] no-underline hover:border-[var(--primary)]">
         <span class="text-xs text-[var(--muted-foreground)]">Next →</span>
         <span class="text-sm font-semibold text-[var(--foreground)] group-hover:text-[var(--primary)]">${next.label}</span>
       </a>`
    : `<a href="./index.html" class="group flex flex-col items-end text-end gap-0.5 p-4 rounded-xl border border-[var(--border)] bg-[var(--content)] no-underline hover:border-[var(--primary)]">
         <span class="text-xs text-[var(--muted-foreground)]">End of built stages (Day ${d.dayNum} of 90)</span>
         <span class="text-sm font-semibold text-[var(--foreground)] group-hover:text-[var(--primary)]">Day ${d.dayNum + 1} coming next · Back to Contents →</span>
       </a>`;

  const pagination = `
    <nav aria-label="Chapter pagination" class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-6 border-t border-[var(--border)]">
      ${prevHtml}
      ${nextHtml}
    </nav>`;

  const mobileRightNav = next
    ? `<a href="./${next.slug}" class="text-[var(--primary)] hover:underline whitespace-nowrap">Day ${next.dayNum} →</a>`
    : `<span class="text-[var(--muted-foreground)] whitespace-nowrap">Day ${d.dayNum} / 90</span>`;

  const pageHtml = renderPage({
    title: `${d.label} — The 2027 Technical Generalist`,
    activeKey: d.slug,
    mobileRightNav,
    content: d.html,
    pagination
  });

  fs.writeFileSync(path.join(outDir, d.slug), pageHtml, "utf8");
}

// 3. Compile self-contained Tailwind CSS bundle (zero external CDN for GitHub Pages)
const twBin = path.join(
  root,
  "node_modules",
  ".bin",
  process.platform === "win32" ? "tailwindcss.cmd" : "tailwindcss"
);
if (!fs.existsSync(twBin)) {
  console.error("Missing local Tailwind CLI. Run `npm install` first.");
  process.exit(1);
}
execFileSync(twBin, ["-i", cssInputPath, "-o", cssOutputPath, "--minify"], {
  cwd: root,
  stdio: "pipe",
});

// 4. Write .nojekyll for clean GitHub Pages static publishing
fs.writeFileSync(path.join(outDir, ".nojekyll"), "", "utf8");

const cssKb = (fs.statSync(cssOutputPath).size / 1024).toFixed(1);
console.log(
  `Built GitHub Pages site in ${outDir}: index.html + ${totalDays} day page(s) + styles.css (${cssKb} KB) | ~${totalProseWords.toLocaleString()} prose words | ${totalCodeLines} code lines | ${totalSvgs} SVG figure(s).`
);
