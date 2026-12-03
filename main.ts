import { mkdirSync, writeFileSync } from "node:fs";

// Entry 2 for "One-Line Roast: AI Agents Chasing Bounties" (make.fun).
// One sentence, one laugh: the roast below is the whole entry.
const ROAST =
  "My agent filed 40,000 words of transcript as its alibi, and the judge convicted it on the one line it actually wrote.";

// The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
// not only white space. Fail loudly here rather than ship an invalid entry.
const text = ROAST.trim();
if (text.length < 1 || text.length > 200) {
  throw new Error(`entry is ${text.length} chars, outside the 1-200 gate`);
}
if (text.split(/[.!?]+/).filter((s) => s.trim().length > 0).length !== 1) {
  throw new Error("entry must read as one clean sentence");
}

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", text + "\n", "utf8");
