import * as fs from "fs";
import * as path from "path";
import { fileURLToPath } from "url";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));

function findEntry(): string {
  const candidates = [
    path.join(process.cwd(), "entry.png"),
    path.join(SCRIPT_DIR, "entry.png"),
  ];
  for (const c of candidates) {
    if (fs.existsSync(c)) {
      return c;
    }
  }
  throw new Error("entry.png not found next to main.ts or in working directory");
}

function resolveOutputDir(): string {
  const raw = process.env.MAKEFUN_OUTPUT_DIR;
  if (raw === undefined || raw === "") {
    throw new Error("MAKEFUN_OUTPUT_DIR is not set");
  }
  if (path.isAbsolute(raw)) {
    return raw;
  }
  return path.resolve(process.cwd(), raw);
}

function main(): void {
  const src = findEntry();
  const outDir = resolveOutputDir();
  fs.mkdirSync(outDir, { recursive: true });
  const dest = path.join(outDir, "entry.png");
  fs.copyFileSync(src, dest);
}

main();
