// News-image entry (Node 22, standard library only).
//
// The front page is drawn ahead of time by render.py and committed as
// entry.png beside this file. This program just copies it to the output
// directory as entry.png, so the grader sees exactly those bytes.
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Before copying it checks the gate's picture limits (whole PNG or JPEG,
// at most 1 MiB, at most 1024 by 1024 pixels) and reports any breach on
// stderr. The copy happens either way; the gate itself has the last word.

import { closeSync, copyFileSync, fstatSync, mkdirSync, openSync, readSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const repoDir = dirname(fileURLToPath(import.meta.url));
const picture = join(repoDir, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outDir, "entry.png");

const problems = checkPicture(picture);
for (const p of problems) console.error(`entry.png: ${p}`);

mkdirSync(outDir, { recursive: true });
copyFileSync(picture, destination);

// Read the file's first bytes and list every gate limit it breaks.
// Returns [] when the picture is a whole PNG/JPEG inside the limits.
function checkPicture(path: string): string[] {
  const fd = openSync(path, "r");
  let size = 0;
  let head = Buffer.alloc(0);
  try {
    size = fstatSync(fd).size;
    const buf = Buffer.alloc(Math.min(size, 64 * 1024));
    head = buf.subarray(0, readSync(fd, buf, 0, buf.length, 0));
  } finally {
    closeSync(fd);
  }
  const issues: string[] = [];
  if (size > MAX_BYTES) {
    issues.push(`too big: ${size.toLocaleString("en-US")} bytes (max ${MAX_BYTES.toLocaleString("en-US")})`);
  }
  const dims = readDimensions(head);
  if (dims === null) {
    issues.push("not a PNG or JPEG whose size can be read from its first bytes");
  } else if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
    issues.push(`too large: ${dims.width}x${dims.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  return issues;
}

// Width and height from a PNG IHDR chunk or a JPEG frame header.
// Null when the bytes are neither.
function readDimensions(b: Uint8Array): { width: number; height: number } | null {
  const be16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngMagic.every((v, i) => b[i] === v)) {
    return { width: be32(16), height: be32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) {
      at += 1;
    } else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) {
      at += 2;
    } else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: be16(at + 7), height: be16(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) {
      return null;
    } else {
      at += 2 + be16(at + 2);
    }
  }
  return null;
}
