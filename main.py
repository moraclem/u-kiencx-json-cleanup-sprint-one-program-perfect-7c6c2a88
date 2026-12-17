"""Emit the judged Node.js 22 program: first record per id wins,
one Map pass, exact numeric id order, every field preserved."""

import os

PROGRAM = """// First record per id wins: one Map pass, exact numeric id order
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join(""));
  const firstById = new Map();
  for (const record of records) {
    // Later duplicates never replace the first, even with different data.
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const kept = [...firstById.values()];
  // Compare, never subtract: 9007199254740991 minus its negative can round;
  // < and > stay exact, put negatives first (not string order), and -0/0
  // share one Map key so the first survives.
  kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  // Untouched records keep every field, nested included; [] gives [].
  process.stdout.write(JSON.stringify(kept));
});
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
