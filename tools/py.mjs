#!/usr/bin/env node
import { spawnSync } from "node:child_process";

const args = process.argv.slice(2);
if (args.length === 0) {
  console.error("Usage: node tools/py.mjs <script.py> [args...]");
  process.exit(2);
}

const candidates =
  process.platform === "win32"
    ? [
        ["py", ["-3"]],
        ["python", []],
        ["python3", []],
      ]
    : [
        ["python3", []],
        ["python", []],
      ];

for (const [bin, prefix] of candidates) {
  const probe = spawnSync(bin, [...prefix, "--version"], { encoding: "utf8" });
  if (probe.error || probe.status !== 0) continue;
  const verText = `${probe.stdout || ""}${probe.stderr || ""}`.trim();
  if (!verText.includes("Python 3")) continue;
  const res = spawnSync(bin, [...prefix, ...args], { stdio: "inherit" });
  process.exit(res.status ?? 1);
}

console.error("error: Python 3.10+ not found (tried python3, python, py -3).");
process.exit(1);
