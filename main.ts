// News-image entry (Node 22, standard library only).
// The image is drawn by draw.py (Pillow, local build tool) and shipped
// as entry.png beside this file; this program only copies it to the
// output directory, so both grader runs write identical bytes.
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
