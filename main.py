"""Write the Best One Line of Python entry to /output/entry.txt."""

import os

ENTRY = "flatten=lambda x:(lambda f:f(f,x))(lambda s,y:[a for b in y for a in (s(s,b) if isinstance(b,list) else [b])])"


def main():
    # Gate: the entry must be 1-500 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The line must run as written: it defines flatten, which flattens
    # arbitrarily nested lists by passing itself as its own argument.
    namespace = {}
    exec(ENTRY, namespace)
    assert namespace["flatten"]([[1, [2, [3, 4]], 5], 6]) == [1, 2, 3, 4, 5, 6]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
