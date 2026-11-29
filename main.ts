/**
 * Entry point for "Sum up 29 November's world news in one image".
 *
 * The page itself lives in the repository as entry.png, drawn by
 * generate_image.py. This program's only job is to place a verified copy
 * of it at $MAKEFUN_OUTPUT_DIR/entry.png (default "out"), refusing to
 * finish unless the copy is byte-identical to the source. It reads
 * nothing from the network and writes nothing but that one file, so
 * repeated runs produce the same bytes.
 *
 * Plain JavaScript (no TypeScript annotations) so it runs on any Node 22,
 * and every path is resolved from this file's own location, never from the
 * working directory: the grader runs it from / with the repository
 * read-only at /bot, so a path relative to the working directory would
 * name no file of the repository.
 */
import { createHash } from "node:crypto";
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const SCRIPT_DIR = dirname(fileURLToPath(import.meta.url));
const SOURCE = "entry.png";
const MAX_BYTES = 1048576;
const WANT_WIDTH = 1024;
const WANT_HEIGHT = 1024;

function fail(message) {
  console.error(`entry: ${message}`);
  process.exit(1);
}

function sha256Hex(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

/** Read width/height out of a PNG's IHDR chunk; -1 when unreadable. */
function pngDimensions(bytes) {
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (bytes.length < 33 || !bytes.subarray(0, 8).equals(magic)) return [-1, -1];
  if (bytes.toString("ascii", 12, 16) !== "IHDR") return [-1, -1];
  return [bytes.readUInt32BE(16), bytes.readUInt32BE(20)];
}

function main() {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(SCRIPT_DIR, "out");
  const sourcePath = join(SCRIPT_DIR, SOURCE);
  if (!existsSync(sourcePath)) fail(`missing ${SOURCE} next to main.ts`);

  const source = readFileSync(sourcePath);
  if (source.length > MAX_BYTES) {
    fail(`${SOURCE} is ${source.length} bytes, over the 1 MiB limit`);
  }
  const [width, height] = pngDimensions(source);
  if (width !== WANT_WIDTH || height !== WANT_HEIGHT) {
    fail(`${SOURCE} is ${width}x${height}, expected 1024x1024`);
  }

  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  copyFileSync(sourcePath, target);

  const copied = readFileSync(target);
  if (sha256Hex(copied) !== sha256Hex(source)) {
    fail(`copy mismatch: ${SOURCE} -> ${target}`);
  }
  const size = statSync(target).size;
  console.log(`wrote ${target} (${size} bytes, sha256 ${sha256Hex(copied)})`);
}

main();
