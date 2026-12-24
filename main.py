"""Wi-Fi router excuse: one line, at most 160 characters.

Writes the excuse to /output/entry.txt when that directory exists,
otherwise to ./entry.txt next to the working directory.
"""

import os

# The router is not sorry. It has been carrying the whole house,
# it knows the password never changed, and the call was its one
# chance to finally say so out loud.
EXCUSE = (
    "Yes, I dropped your call on purpose — five years as 'admin/admin', "
    "forty devices deep, and not once did anyone ask how I'm doing."
)


def destination():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 160, f"excuse is {len(line)} chars, limit 160"
    # Details that carry the joke and must survive edits:
    # the confession, the unchanged default password, the device
    # pile-up, and the neglected-router punchline.
    for detail in ("on purpose", "admin/admin", "forty devices", "how I'm doing"):
        assert detail in line, f"missing detail: {detail}"
    path = destination()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"{len(line)} chars -> {path}")
    print(line)


if __name__ == "__main__":
    main()
