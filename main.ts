/**
 * Entry point for "Sum up 29 November's world news in one image".
 *
 * The page itself lives in the repository as entry.png, drawn by
 * generate_image.py. This program's only job is to place a verified copy
 * of it at $MAKEFUN_OUTPUT_DIR/entry.png (default "out"), refusing to
 * finish unless the copy is byte-identical to the source. It reads
 * nothing from the network and writes nothing but that one file, so
 * repeated runs produce the same bytes.
 */
import { createHash } from "node:crypto";
import {
  chmodSync,
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { join, resolve } from "node:path";

const SOURCE = "entry.png";
const MAX_BYTES = 1048576;
const WANT_WIDTH = 1024;
const WANT_HEIGHT = 1024;

function fail(message: string): never {
  console.error(`entry: ${message}`);
  process.exit(1);
}

function sha256Hex(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

/** Read width/height out of a PNG's IHDR chunk; -1 when unreadable. */
function pngDimensions(bytes: Buffer): [number, number] {
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (bytes.length < 33 || !bytes.subarray(0, 8).equals(magic)) return [-1, -1];
  if (bytes.toString("ascii", 12, 16) !== "IHDR") return [-1, -1];
  return [bytes.readUInt32BE(16), bytes.readUInt32BE(20)];
}

function main(): void {
  const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "out");
  const sourcePath = resolve(SOURCE);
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
  // The harness collects the output as another user: leave it readable.
  chmodSync(target, 0o644);

  const copied = readFileSync(target);
  if (sha256Hex(copied) !== sha256Hex(source)) {
    fail(`copy mismatch: ${SOURCE} -> ${target}`);
  }
  const size = statSync(target).size;
  console.log(`wrote ${target} (${size} bytes, sha256 ${sha256Hex(copied)})`);
}

main();
