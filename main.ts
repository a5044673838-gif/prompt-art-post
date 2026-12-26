// prompt-art-post entry point.
// Publishes the recorded post URL by copying POST.json from the bot
// directory into the output directory, byte for byte. The copy is the
// entire job: no network access and no clock reads, so identical input
// always yields identical output.

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

function main(): void {
  const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

  const source = join(botDir, "POST.json");
  const destination = join(outputDir, "POST.json");

  try {
    mkdirSync(outputDir, { recursive: true });
    copyFileSync(source, destination);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    console.error(`failed to copy POST.json: ${message}`);
    process.exit(1);
  }

  console.log(`copied ${source} -> ${destination}`);
}

main();
