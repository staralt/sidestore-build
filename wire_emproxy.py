"""Point minimuxer's EMProxy target at the locally built xcframework."""
import re
import sys

path = sys.argv[1]
source = open(path).read()
patched, count = re.subn(
    r'(name: "EMProxy",\n)\s*url: "[^"]*",\n\s*checksum: "[^"]*"',
    r'\1            path: "EMProxy.xcframework"',
    source,
)
assert count == 1, f"expected one EMProxy binary target, found {count}"
open(path, "w").write(patched)
