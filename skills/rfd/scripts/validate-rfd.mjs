#!/usr/bin/env node
/**
 * Check RFD metadata and document structure deterministically in Node.js.
 * The validator needs no external dependencies and starts no subprocesses.
 *
 * Usage: node validate-rfd.mjs <path-to-rfd.md> [...]
 */
import fs from "node:fs";
import path from "node:path";

const VALID_STATUSES = new Set([
  "draft",
  "discussion",
  "published",
  "implemented",
  "rejected",
  "superseded",
]);
const VALID_REVERSIBILITY = new Set(["two-way-door", "one-way-door"]);

function stripComment(val) {
  let inSingle = false;
  let inDouble = false;
  for (let i = 0; i < val.length; i++) {
    const ch = val[i];
    if (ch === "'" && !inDouble) inSingle = !inSingle;
    else if (ch === '"' && !inSingle) inDouble = !inDouble;
    else if (ch === "#" && !inSingle && !inDouble && (i === 0 || /\s/.test(val[i - 1]))) {
      return val.slice(0, i).trim();
    }
  }
  return val.trim();
}

function unquote(s) {
  const t = s.trim();
  if ((t.startsWith('"') && t.endsWith('"')) || (t.startsWith("'") && t.endsWith("'"))) {
    return t.slice(1, -1);
  }
  return t;
}

function parseScalarOrInlineList(rawVal) {
  const v = stripComment(rawVal);
  if (v === "" || v === "null" || v === "~") return null;
  if (v.startsWith("[") && v.endsWith("]")) {
    const inner = v.slice(1, -1).trim();
    if (!inner) return [];
    return inner.split(",").map((x) => unquote(x)).filter((x) => x.length > 0);
  }
  return unquote(v);
}

function parseFrontmatter(filePath) {
  const raw = fs.readFileSync(filePath, "utf8");
  const m = raw.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
  if (!m) return { error: "Missing YAML frontmatter delimited by ---", fm: null, body: raw };

  const fm = {};
  let currentListKey = null;
  for (const line of m[1].split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    if (/^\s*-\s+/.test(line) && currentListKey) {
      if (!Array.isArray(fm[currentListKey])) fm[currentListKey] = [];
      const item = parseScalarOrInlineList(trimmed.replace(/^-\s+/, ""));
      if (item !== null) fm[currentListKey].push(item);
      continue;
    }
    const kv = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (!kv) continue;
    const key = kv[1];
    const rest = stripComment(kv[2]);
    if (rest === "") {
      fm[key] = [];
      currentListKey = key;
    } else {
      fm[key] = parseScalarOrInlineList(kv[2]);
      currentListKey = null;
    }
  }
  return { error: null, fm, body: m[2] };
}

function validateFile(filePath) {
  const abs = path.resolve(filePath);
  const errors = [];
  const warnings = [];
  const { error, fm, body } = parseFrontmatter(abs);
  if (error) return { file: abs, errors: [error], warnings };

  const present = (key) => typeof fm[key] === "string" && fm[key].trim().length > 0;
  for (const k of ["id", "title", "status", "date_created", "reversibility"]) {
    if (!present(k)) errors.push(`Missing required field: ${k}`);
  }
  if (fm.id && !/^RFD-\d{4}$/.test(String(fm.id))) {
    errors.push(`Invalid id "${fm.id}" (expected RFD-NNNN)`);
  }
  if (fm.status && !VALID_STATUSES.has(String(fm.status))) {
    errors.push(`Invalid status "${fm.status}" (allowed: ${[...VALID_STATUSES].join(", ")})`);
  }
  for (const arrKey of ["authors", "affects", "tags", "deciders"]) {
    if (!Array.isArray(fm[arrKey]) || !fm[arrKey].some(v => typeof v === "string" && v.trim())) {
      errors.push(`Missing non-empty list field: ${arrKey}`);
    }
  }
  if (fm.reversibility && !VALID_REVERSIBILITY.has(String(fm.reversibility))) {
    errors.push(`Invalid reversibility "${fm.reversibility}" (expected two-way-door | one-way-door)`);
  }

  const st = String(fm.status || "");
  if (st === "published" && !present("date_decided")) {
    errors.push("status=published requires date_decided");
  }
  if (st === "implemented") {
    if (!present("date_decided")) errors.push("status=implemented requires date_decided");
    if (!present("date_implemented")) errors.push("status=implemented requires date_implemented");
    if (!Array.isArray(fm.related_prs) || fm.related_prs.length === 0) {
      warnings.push("status=implemented should link at least one implementation PR/MR in related_prs");
    }
  }
  if (st === "superseded" && !present("superseded_by")) {
    errors.push("status=superseded requires superseded_by");
  }

  if (!/^##\s+1\.\s+TL;DR/im.test(body)) errors.push("Missing core section: ## 1. TL;DR and decision");
  if (!/^##\s+2\.\s+Context/im.test(body)) errors.push("Missing core section: ## 2. Context and problem statement");
  if (!/^##\s+3\.\s+Considered options/im.test(body)) errors.push("Missing core section: ## 3. Considered options and trade-offs");
  if (!/^##\s+4\.\s+Consequences/im.test(body)) errors.push("Missing core section: ## 4. Consequences and risks");

  if (st === "published" || st === "implemented") {
    if (/<!--\s*TODO|\bTODO\b/.test(body)) {
      errors.push(`Finalized RFD (${st}) still contains TODO markers`);
    }
    if (/^- \[ \]/m.test(body)) {
      errors.push(`Finalized RFD (${st}) still contains unchecked Open Questions (- [ ])`);
    }
  }

  if (fm.reversibility === "one-way-door") {
    if (!/^##\s+5\./m.test(body)) errors.push("Missing design section 5");
    if (!/^##\s+6\./m.test(body)) errors.push("Missing recovery section 6");
  }
  if (fm.reversibility === "two-way-door" && (/^##\s+5\./m.test(body) || /^##\s+6\./m.test(body))) {
    warnings.push("Two-way-door RFD keeps optional Sections 5 or 6; verify they are needed");
  }

  return { file: abs, errors, warnings };
}

const files = process.argv.slice(2);
if (!files.length) {
  console.error("Usage: node validate-rfd.mjs <rfd.md> [...]");
  process.exit(2);
}

let failed = 0;
for (const f of files) {
  const res = validateFile(f);
  const ok = res.errors.length === 0;
  if (!ok) failed++;
  console.log(`${ok ? "PASS" : "FAIL"} ${res.file}`);
  for (const e of res.errors) console.log(`  ERROR: ${e}`);
  for (const w of res.warnings) console.log(`  WARN : ${w}`);
}
process.exit(failed === 0 ? 0 : 1);
