const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { createHash } = require("node:crypto");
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

function escapeAttr(str) {
  return decodeHtmlEntities(String(str))
    .replace(/&/g, "&amp;")
    .replace(/"/g, "&quot;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function stripDayPrefix(label) {
  return label.replace(/^Day\s+\d+\s*[·:\-–—]\s*/i, "").trim();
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

function highlightCodeBlocks(articleHtml, dayNum) {
  let codeIdx = 0;
  const pDay = pad2(dayNum);
  return articleHtml.replace(
    /<pre([^>]*class="[^"]*book-code[^"]*"[^>]*)><code([^>]*)>([\s\S]*?)<\/code><\/pre>/g,
    (fullMatch, preAttrs, codeAttrs, rawInner, offset) => {
      codeIdx++;
      const before = articleHtml.slice(Math.max(0, offset - 350), offset);
      const lang = inferLanguage(codeAttrs, before);
      const decoded = decodeHtmlEntities(rawInner);
      const result = lang
        ? hljs.highlight(decoded, { language: lang, ignoreIllegals: true })
        : hljs.highlightAuto(decoded, ["typescript", "python", "sql", "yaml", "json", "bash", "markdown"]);
      const detectedLang = lang || result.language || "plaintext";
      const codeId = `code-d${pDay}-${codeIdx}`;
      const langLabel = detectedLang === "plaintext" ? "code" : detectedLang;
      return `<div class="code-block-wrap copyable"><span class="copy"><button type="button" class="copy-button" command="--copy" commandfor="${codeId}" aria-label="Copy ${escapeAttr(langLabel)} code"><span class="copy-icon" aria-hidden="true"></span></button><span class="copy-tip" role="status"></span></span><pre${preAttrs} tabindex="0" data-lang="${detectedLang}"><code id="${codeId}" class="hljs language-${detectedLang}">${result.value}</code></pre></div>`;
    }
  );
}

function addHeadingIds(articleHtml) {
  const headerRanges = [];
  for (const hm of articleHtml.matchAll(/<header\b[\s\S]*?<\/header>/gi)) {
    headerRanges.push([hm.index, hm.index + hm[0].length]);
  }
  const inHeader = (pos) => headerRanges.some(([s, e]) => pos >= s && pos < e);
  const usedIds = new Set();
  for (const im of articleHtml.matchAll(/\bid="([^"]+)"/gi)) usedIds.add(im[1]);

  let secIdx = 0;
  return articleHtml.replace(/<(h[23])([^>]*)>([\s\S]*?)<\/\1>/gi, (full, tag, attrs, inner, offset) => {
    if (inHeader(offset)) return full;
    secIdx++;
    if (/\bid="/i.test(attrs)) return full;
    const plain = decodeHtmlEntities(inner.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
    const slug = plain.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 48);
    let candidate = slug ? `sec-${secIdx}-${slug}` : `sec-${secIdx}`;
    let uniq = candidate;
    let suffix = 2;
    while (usedIds.has(uniq)) uniq = `${candidate}-${suffix++}`;
    usedIds.add(uniq);
    return `<${tag}${attrs} id="${uniq}">${inner}</${tag}>`;
  });
}

function splitFirstBalancedStrong(liHtml) {
  const openRe = /<strong\b[^>]*>/i;
  const openMatch = openRe.exec(liHtml);
  if (!openMatch) return null;
  let pos = openMatch.index + openMatch[0].length;
  let depth = 1;
  const tagRe = /<\/?strong\b[^>]*>/gi;
  tagRe.lastIndex = pos;
  let m;
  while ((m = tagRe.exec(liHtml)) !== null) {
    if (m[0].toLowerCase().startsWith("</")) {
      depth--;
      if (depth === 0) {
        const qHtml = liHtml.slice(0, m.index + m[0].length).trim();
        const aHtml = liHtml.slice(m.index + m[0].length).trim();
        if (!aHtml) return null;
        return { qHtml, aHtml };
      }
    } else {
      depth++;
    }
  }
  return null;
}

function appendClassAttr(attrs, extraClasses) {
  if (/\bclass="/i.test(attrs)) {
    return attrs.replace(/\bclass="([^"]*)"/i, (_, existing) => `class="${existing} ${extraClasses}"`);
  }
  return `${attrs} class="${extraClasses}"`;
}

function enhanceRetentionChecks(articleHtml, dayNum) {
  const pDay = pad2(dayNum);
  let itemIdx = 0;

  return articleHtml.replace(
    /(<section\b[^>]*>)([\s\S]*?)(<\/section>)/gi,
    (secFull, secOpen, secBody, secClose) => {
      if (!/<h[234]\b[^>]*>[^<]*(?:Retention Check|Rapid Retention)/i.test(secBody)) {
        return secFull;
      }

      let body = secBody;
      let count = 0;

      if (/<ol\b/i.test(body)) {
        body = body.replace(/<li\b([^>]*)>([\s\S]*?)<\/li>/gi, (liFull, liAttrs, liInner) => {
          const split = splitFirstBalancedStrong(liInner);
          if (!split) return liFull;
          itemIdx++;
          count++;
          const ansId = `rc-d${pDay}-${itemIdx}`;
          return `<li${appendClassAttr(liAttrs, "rc-item")}><div class="rc-q-row"><div class="rc-q-text">${split.qHtml}</div><button type="button" class="rc-toggle-btn" aria-expanded="false" aria-controls="${ansId}">Reveal answer</button></div><div class="rc-answer-shell" id="${ansId}" hidden="until-found"><div class="rc-answer-body">${split.aHtml}</div></div></li>`;
        });
      } else {
        body = body.replace(
          /<div\b([^>]*)>\s*(<p\b[^>]*font-semibold[^>]*>[\s\S]*?<\/p>)\s*((?:<p\b[\s\S]*?<\/p>\s*)+)<\/div>/gi,
          (cardFull, divAttrs, qPara, ansParas) => {
            itemIdx++;
            count++;
            const ansId = `rc-d${pDay}-${itemIdx}`;
            return `<div${appendClassAttr(divAttrs, "rc-card-item")}><div class="rc-q-row">${qPara.trim()}<button type="button" class="rc-toggle-btn" aria-expanded="false" aria-controls="${ansId}">Reveal answer</button></div><div class="rc-answer-shell" id="${ansId}" hidden="until-found"><div class="rc-answer-body space-y-1.5">${ansParas.trim()}</div></div></div>`;
          }
        );
      }

      if (count === 0) return secFull;

      const toolbarHtml = `<div class="rc-toolbar" data-rc-toolbar><span class="rc-status" data-rc-status>0 / ${count} revealed</span><div class="rc-toolbar-actions"><button type="button" class="rc-toolbar-btn" data-rc-quiz-toggle aria-pressed="true">Quiz Mode: On</button><button type="button" class="rc-toolbar-btn" data-rc-reveal-all>Reveal all</button></div></div>`;
      body = body.replace(/(<\/h[234]>)/i, `$1\n${toolbarHtml}`);
      return `${secOpen.replace(/^<section\b/i, "<section data-rc-section")}${body}${secClose}`;
    }
  );
}

function extractDaySearchSections(articleHtml, fallbackTitle) {
  const cleanHtml = articleHtml
    .replace(/<svg\b[\s\S]*?<\/svg>/gi, " ")
    .replace(/<header\b[\s\S]*?<\/header>/gi, " ");
  const hMatches = [...cleanHtml.matchAll(/<h([23])\b[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/gi)];
  const toPlain = (s) =>
    decodeHtmlEntities(
      s
        .replace(/<pre\b[\s\S]*?<\/pre>/gi, " ")
        .replace(/<[^>]+>/g, " ")
    )
      .replace(/&[a-z#0-9]+;/gi, " ")
      .replace(/\s+/g, " ")
      .trim();

  if (hMatches.length === 0) {
    return [{ id: "page-content", h: fallbackTitle, s: toPlain(cleanHtml).slice(0, 260), k: toPlain(cleanHtml).slice(0, 900) }];
  }

  const out = [];
  for (let i = 0; i < hMatches.length; i++) {
    const cur = hMatches[i];
    const start = cur.index + cur[0].length;
    const end = i + 1 < hMatches.length ? hMatches[i + 1].index : cleanHtml.length;
    const slice = cleanHtml.slice(start, end);
    const heading = decodeHtmlEntities(cur[3].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
    const bodyText = toPlain(slice);
    // Keep concise readable preview `s` plus deduplicated keyword terms `k` for fast accurate matching
    const snippet = bodyText.slice(0, 220);
    const tailWords = bodyText
      .slice(220, 1400)
      .toLowerCase()
      .split(/[^a-z0-9_+#.-]+/)
      .filter((w) => w.length >= 3);
    const seen = new Set(snippet.toLowerCase().split(/[^a-z0-9_+#.-]+/));
    const uniqKeywords = [];
    for (const w of tailWords) {
      if (!seen.has(w)) {
        seen.add(w);
        uniqKeywords.push(w);
        if (uniqKeywords.length >= 45) break;
      }
    }
    out.push({
      id: cur[2],
      h: heading,
      s: snippet,
      k: uniqKeywords.join(" "),
    });
  }
  return out;
}

fs.mkdirSync(partsDir, { recursive: true });
fs.mkdirSync(outDir, { recursive: true });

const PART_META = {
  1: { roman: "I", shortTitle: "AI-Native & Big Tech Ops", title: "Part I · AI-Native, Big Tech Ops & Strategy", range: "Days 1–10", start: 1, end: 10 },
  2: { roman: "II", shortTitle: "Storage, Sharding & Systems", title: "Part II · Storage, Replication, Sharding & Systems", range: "Days 11–20", start: 11, end: 20 },
  3: { roman: "III", shortTitle: "Transactions & Consensus", title: "Part III · Transactions, Consensus & Stateful Design", range: "Days 21–30", start: 21, end: 30 },
  4: { roman: "IV", shortTitle: "Scale Architectures & Trees", title: "Part IV · Classic Scale Architectures & Trees", range: "Days 31–40", start: 31, end: 40 },
  5: { roman: "V", shortTitle: "AI/ML Infra & Graphs", title: "Part V · AI/ML Infrastructure & Graphs", range: "Days 41–50", start: 41, end: 50 },
  6: { roman: "VI", shortTitle: "Code Review & Concurrency", title: "Part VI · Code Reviews, Concurrency & Heaps", range: "Days 51–60", start: 51, end: 60 },
  7: { roman: "VII", shortTitle: "Prod Debugging & DP", title: "Part VII · Prod Debugging, Stacks & Dynamic Prog", range: "Days 61–70", start: 61, end: 70 },
  8: { roman: "VIII", shortTitle: "Flattened Orgs & ROI", title: "Part VIII · Flattened Orgs, ROI & Staff Alignment", range: "Days 71–80", start: 71, end: 80 },
  9: { roman: "IX", shortTitle: "Stories, Comp & Mocks", title: "Part IX · Executive Stories, Hiring & Mocks", range: "Days 81–90", start: 81, end: 90 }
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
  for (const m of html.matchAll(/<pre\b[^>]*><code[^>]*>([\s\S]*?)<\/code><\/pre>/gi)) {
    if (/<[\s=0-9a-zA-Z_]/.test(m[1])) {
      errors.push(`${file}: Unescaped '<' inside <pre><code> block (must use &lt;).`);
      break;
    }
  }
  for (const m of html.matchAll(/<text\b[^>]*>([\s\S]*?)<\/text>/gi)) {
    if (/<code\b/i.test(m[1])) {
      errors.push(`${file}: Invalid HTML <code> inside SVG <text> (use <tspan>).`);
      break;
    }
  }
  const proseNoPreCodeSvg = html
    .replace(/<pre\b[\s\S]*?<\/pre>/gi, " ")
    .replace(/<code\b[\s\S]*?<\/code>/gi, " ")
    .replace(/<svg\b[\s\S]*?<\/svg>/gi, " ");
  if (/`[^`\n]{1,70}`/.test(proseNoPreCodeSvg)) {
    errors.push(`${file}: Raw Markdown backticks leaked into HTML prose (use <code class="inline-code">).`);
  }
  for (const m of html.matchAll(/<svg\b[\s\S]*?<\/svg>/gi)) {
    if (/`[^`\n]{1,70}`/.test(m[0])) {
      errors.push(`${file}: Raw Markdown backticks leaked into an SVG (use <tspan> in <text>, plain text in <desc>).`);
      break;
    }
  }
  const codeMinutes = html.match(/data-time="[^"]*?(\d+)m code/);
  if (codeMinutes) {
    for (const m of html.matchAll(/Coding Block[^<]{0,14}~(\d+)[ -]Min/g)) {
      if (m[1] !== codeMinutes[1]) {
        errors.push(`${file}: Coding-block label ~${m[1]} min disagrees with data-time (${codeMinutes[1]}m code).`);
        break;
      }
    }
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

    const pageTitleM = body.match(/<h2\b[^>]*>([\s\S]*?)<\/h2>/i);
    const fullTitle = pageTitleM
      ? decodeHtmlEntities(pageTitleM[1].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim()
      : label;

    const withHeadingIds = addHeadingIds(
      fullArticle.replace(/\s*pb-16 border-b border-\[var\(--border\)\]/g, "")
    );
    const withQuiz = enhanceRetentionChecks(withHeadingIds, dayNum);
    const pageArticle = highlightCodeBlocks(withQuiz, dayNum);

    if (!/data-rc-section/.test(pageArticle)) {
      errors.push(`${file} (day-${dayNum}): Retention Check Quiz Mode transform did not match any Q&A items.`);
    }

    const searchSections = extractDaySearchSections(withHeadingIds, fullTitle);

    days.push({
      dayNum,
      slug: `day-${pad2(dayNum)}.html`,
      label,
      fullTitle,
      shortLabel: stripDayPrefix(label),
      partNum,
      readTime,
      proseWords,
      codeLines,
      svgs,
      searchSections,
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

const byPart = new Map();
for (const d of days) {
  if (!byPart.has(d.partNum)) byPart.set(d.partNum, []);
  byPart.get(d.partNum).push(d);
}

function buildSidebar(activeKey, activePartNum) {
  const partsHtml = [];
  const homeCurrent = activeKey === "index" ? ' aria-current="page"' : "";
  partsHtml.push(
    `<a href="./index.html" data-nav-home${homeCurrent} class="toc-home-link">
       <span class="toc-home-icon" aria-hidden="true">⌂</span>
       <span>Book Cover &amp; Contents</span>
     </a>`
  );

  for (const [pKey, meta] of Object.entries(PART_META)) {
    const pNum = Number(pKey);
    const partDays = byPart.get(pNum) || [];
    if (partDays.length === 0) continue;

    const isOpen = activePartNum === pNum || (activeKey === "index" && pNum === 1);
    const linksHtml = partDays
      .map((d) => {
        const currentAttr = activeKey === d.slug ? ' aria-current="page"' : "";
        const searchText = escapeAttr(`day ${d.dayNum} ${pad2(d.dayNum)} part ${meta.roman} ${d.label} ${meta.title}`.toLowerCase());
        return `<a href="./${d.slug}" data-day-link="${d.dayNum}" data-part-num="${pNum}" data-search="${searchText}"${currentAttr} class="toc-link" title="${escapeAttr(d.label)}">
          <span class="toc-day-badge" aria-hidden="true">${pad2(d.dayNum)}</span>
          <span class="toc-day-title">${d.shortLabel}</span>
        </a>`;
      })
      .join("\n");

    partsHtml.push(
      `<details class="part-group" data-part-group="${pNum}"${isOpen ? " open" : ""}>
        <summary class="part-summary">
          <span class="part-summary-label">
            <span class="part-summary-roman">P${meta.roman}</span>
            <span class="part-summary-name">${meta.shortTitle}</span>
          </span>
          <span class="part-summary-count" data-part-count="${pNum}" data-part-total="${partDays.length}">0/${partDays.length}</span>
        </summary>
        <div class="part-group-list">
          ${linksHtml}
        </div>
      </details>`
    );
  }
  return partsHtml.join("\n");
}

function buildTopbarStepper(prev, next, currentDay) {
  const prevLink = prev
    ? `<a href="./${prev.slug}" data-shortcut-prev class="topbar-icon-btn" aria-label="Previous chapter: ${escapeAttr(prev.label)}" title="Previous: ${escapeAttr(prev.label)} (Alt+←)">‹</a>`
    : currentDay
      ? `<a href="./index.html" data-shortcut-prev class="topbar-icon-btn" aria-label="Back to Table of Contents" title="Contents (Alt+←)">‹</a>`
      : `<span class="topbar-icon-btn is-disabled" aria-hidden="true">‹</span>`;

  const nextLink = next
    ? `<a href="./${next.slug}" data-shortcut-next class="topbar-icon-btn" aria-label="Next chapter: ${escapeAttr(next.label)}" title="Next: ${escapeAttr(next.label)} (Alt+→)">›</a>`
    : !currentDay && days.length > 0
      ? `<a href="./${days[0].slug}" data-shortcut-next class="topbar-icon-btn" aria-label="Start Day 1" title="Start Day 1 (Alt+→)">›</a>`
      : `<span class="topbar-icon-btn is-disabled" aria-hidden="true">›</span>`;

  return `<div class="topbar-stepper" role="group" aria-label="Chapter quick navigation">${prevLink}${nextLink}</div>`;
}

// Build static offline search index first so its content hash can cache-bust links
const searchIndexPayload = {
  days: days.map((d) => ({
    d: d.dayNum,
    u: d.slug,
    p: d.partNum,
    r: (PART_META[d.partNum] && PART_META[d.partNum].roman) || String(d.partNum),
    t: d.fullTitle,
    l: d.label,
    m: d.readTime,
    sec: d.searchSections,
  })),
};
const searchIndexJson = JSON.stringify(searchIndexPayload);
const searchIndexPath = path.join(outDir, "search-index.json");
fs.writeFileSync(searchIndexPath, searchIndexJson, "utf8");
const searchVersion = createHash("sha256").update(searchIndexJson).digest("hex").slice(0, 10);

function renderPage({ title, activeKey, activePartNum, breadcrumb, topbarStepper, content, pagination }) {
  const sidebarHtml = buildSidebar(activeKey, activePartNum);
  return shell
    .replace("<!-- {{PAGE_TITLE}} -->", title)
    .replaceAll("<!-- {{BUILD_STATUS}} -->", buildStatus)
    .replaceAll("<!-- {{TOTAL_BUILT}} -->", String(totalDays))
    .replaceAll("<!-- {{SEARCH_INDEX_URL}} -->", `./search-index.json?v=${searchVersion}`)
    .replace("<!-- {{PAGE_BREADCRUMB}} -->", breadcrumb)
    .replace("<!-- {{TOPBAR_STEPPER}} -->", topbarStepper)
    .replaceAll("<!-- {{SIDEBAR_NAV}} -->", sidebarHtml)
    .replace("<!-- {{PAGE_CONTENT}} -->", content)
    .replace("<!-- {{PAGE_PAGINATION}} -->", pagination);
}

// Clean old single-page file if present so dist/ stays tidy
const legacyPath = path.join(outDir, "ebook-90-days.html");
if (fs.existsSync(legacyPath)) fs.unlinkSync(legacyPath);

// 1. Build Cover & Table of Contents page (dist/index.html)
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
    <section class="space-y-3 pt-4" id="part-${pNum}">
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
      <div class="pt-1 flex flex-wrap items-center gap-3">
        <a data-continue-link href="./day-01.html" class="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-[var(--primary)] text-[var(--primary-foreground)] text-sm font-semibold no-underline hover:opacity-90">
          Start Day 1 →
        </a>
        <button type="button" popovertarget="reader-settings-popover" class="inline-flex items-center gap-1.5 px-3.5 py-2.5 rounded-lg border border-[var(--border)] bg-[var(--card)] text-[var(--foreground)] text-sm font-medium cursor-pointer hover:border-[var(--primary)]">
          <span class="font-serif font-bold">Aa</span> Display &amp; Themes
        </button>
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
  activePartNum: 1,
  breadcrumb: `<span class="crumb-current">The 2027 Technical Generalist</span><span class="crumb-sep hidden sm:inline" aria-hidden="true">·</span><span class="crumb-part hidden sm:inline">${buildStatus}</span>`,
  topbarStepper: buildTopbarStepper(null, null, null),
  content: coverContent,
  pagination: ""
});
fs.writeFileSync(path.join(outDir, "index.html"), indexHtml, "utf8");

// 2. Build One Dedicated Page Per Day (dist/day-01.html .. dist/day-NN.html)
for (let i = 0; i < days.length; i++) {
  const d = days[i];
  const prev = i > 0 ? days[i - 1] : null;
  const next = i < days.length - 1 ? days[i + 1] : null;
  const partMeta = PART_META[d.partNum] || { roman: String(d.partNum), shortTitle: `Part ${d.partNum}` };

  const prevPartMeta = prev ? PART_META[prev.partNum] : null;
  const nextPartMeta = next ? PART_META[next.partNum] : null;

  const prevHtml = prev
    ? `<a href="./${prev.slug}" class="nav-card group">
         <span class="nav-card-eyebrow">← Previous · Part ${prevPartMeta ? prevPartMeta.roman : prev.partNum}</span>
         <span class="nav-card-title">${prev.label}</span>
       </a>`
    : `<a href="./index.html" class="nav-card group">
         <span class="nav-card-eyebrow">← Back to Start</span>
         <span class="nav-card-title">Book Cover &amp; Contents</span>
       </a>`;

  const nextHtml = next
    ? `<a href="./${next.slug}" class="nav-card nav-card-end group">
         <span class="nav-card-eyebrow">Next · Part ${nextPartMeta ? nextPartMeta.roman : next.partNum} →</span>
         <span class="nav-card-title">${next.label}</span>
       </a>`
    : d.dayNum === 90
      ? `<a href="./index.html" class="nav-card nav-card-end nav-card-complete group">
           <span class="nav-card-eyebrow">Complete 90-Day Edition (90 / 90)</span>
           <span class="nav-card-title">Back to Book Cover &amp; Contents →</span>
         </a>`
      : `<a href="./index.html" class="nav-card nav-card-end group">
           <span class="nav-card-eyebrow">End of built stages (Day ${d.dayNum} of 90)</span>
           <span class="nav-card-title">Day ${d.dayNum + 1} coming next · Contents →</span>
         </a>`;

  const pagination = `
    <nav aria-label="Chapter pagination" class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-6 border-t border-[var(--border)]">
      ${prevHtml}
      ${nextHtml}
    </nav>`;

  const breadcrumb = `
    <a href="./index.html" class="crumb-home">Contents</a>
    <span class="crumb-sep" aria-hidden="true">/</span>
    <span class="crumb-part hidden sm:inline">Part ${partMeta.roman}</span>
    <span class="crumb-sep hidden sm:inline" aria-hidden="true">/</span>
    <span class="crumb-current" title="${escapeAttr(d.label)}">Day ${d.dayNum} <span class="hidden md:inline font-normal text-[var(--muted-foreground)]">· ${d.shortLabel}</span></span>`;

  const pageHtml = renderPage({
    title: `${d.label} — The 2027 Technical Generalist`,
    activeKey: d.slug,
    activePartNum: d.partNum,
    breadcrumb,
    topbarStepper: buildTopbarStepper(prev, next, d),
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

const cssVersion = createHash("sha256").update(fs.readFileSync(cssOutputPath)).digest("hex").slice(0, 10);
for (const file of fs.readdirSync(outDir).filter((name) => name.endsWith(".html"))) {
  const pagePath = path.join(outDir, file);
  const page = fs.readFileSync(pagePath, "utf8");
  fs.writeFileSync(pagePath, page.replace('href="./styles.css"', `href="./styles.css?v=${cssVersion}"`), "utf8");
}

// 4. Write .nojekyll for clean GitHub Pages static publishing
fs.writeFileSync(path.join(outDir, ".nojekyll"), "", "utf8");

const cssKb = (fs.statSync(cssOutputPath).size / 1024).toFixed(1);
console.log(
  `Built GitHub Pages site in ${outDir}: index.html + ${totalDays} day page(s) + styles.css (${cssKb} KB) | ~${totalProseWords.toLocaleString()} prose words | ${totalCodeLines} code lines | ${totalSvgs} SVG figure(s).`
);
