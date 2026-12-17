import os

ENTRY = """// main.mjs: whole-line compare, no field parsing.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const dest = `/output/${name.slice(0, -3)}.out`;
  let text = readFileSync(`/input/${name}`, 'utf8');
  if (!text) { writeFileSync(dest, ''); continue; }
  if (text.endsWith('\\n\\n')) text = text.slice(0, -1); // drop trailing empty line
  const nl = text.indexOf('\\n');
  const out = [nl < 0 ? text : text.slice(0, nl)]; // header once
  const seen = new Set(); // data only: header twin survives
  let pos = nl < 0 ? text.length : nl + 1;
  while (pos < text.length) { // one pass, no split()
    let end = text.indexOf('\\n', pos);
    if (end < 0) end = text.length;
    const line = text.slice(pos, end); // keeps \\r
    if (!seen.has(line)) { seen.add(line); out.push(line); }
    pos = end + 1;
  }
  writeFileSync(dest, out.join('\\n') + '\\n');
}
"""


def main():
    # Kit gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 chars, got {len(ENTRY)}")
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
