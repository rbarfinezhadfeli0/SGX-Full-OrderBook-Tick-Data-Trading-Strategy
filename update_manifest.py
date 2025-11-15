#!/usr/bin/env python3
"""Update manifest with current statistics."""

import json
import hashlib
from pathlib import Path
from datetime import datetime

docs_dir = Path('docs')
manifest_path = docs_dir / 'manifest.json'

# Load existing manifest
with open(manifest_path, 'r') as f:
    manifest = json.load(f)

# Recalculate statistics
total_bytes = 0
total_words = 0
doc_count = 0
checksums = {}

for md_file in docs_dir.rglob('*.md'):
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
        total_bytes += len(content)
        total_words += len(content.split())
        doc_count += 1

        # Calculate checksum
        checksum = hashlib.sha256(content.encode()).hexdigest()
        rel_path = str(md_file.relative_to(docs_dir))
        checksums[rel_path] = checksum

# Update manifest
manifest['docs_count'] = doc_count
manifest['bytes_written'] = total_bytes
manifest['words_estimated'] = total_words
manifest['checksums'] = checksums
manifest['timestamp_end'] = datetime.now().isoformat()

# Save
with open(manifest_path, 'w') as f:
    json.dump(manifest, f, indent=2)

print(f"Updated manifest:")
print(f"  Docs: {doc_count}")
print(f"  Bytes: {total_bytes:,}")
print(f"  Words: {total_words:,}")
