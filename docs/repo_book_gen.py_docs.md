# Documentation: repo_book_gen.py

## File Metadata
- **File Path**: `repo_book_gen.py`
- **File Size**: 40,169 bytes
- **File Type**: .py
- **Last Modified**: 2025-11-15T09:51:21.257298

## Overview

This file is part of the SGX Full OrderBook Tick Data Trading Strategy repository.

### Content

```
#!/usr/bin/env python3
"""
World's Best Repo Book Generator - Complete Implementation
Generates comprehensive documentation for entire repository.
"""

import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import csv
import mimetypes

class RepoBookGenerator:
    def __init__(self, repo_root, docs_dir="docs"):
        self.repo_root = Path(repo_root)
        self.docs_dir = self.repo_root / docs_dir
        self.manifest = {
            "repo_name": os.path.basename(repo_root),
            "repo_fingerprint": "",
            "file_count": 0,
            "docs_count": 0,
            "bytes_written": 0,
            "words_estimated": 0,
            "timestamp_start": datetime.now().isoformat(),
            "timestamp_end": "",
            "generator_version": "1.0.0",
            "files": [],
            "checksums": {}
        }
        self.all_keywords = defaultdict(list)
        self.verification_issues = []
        self.progress_log = []

        # File classification
        self.text_extensions = {'.py', '.txt', '.md', '.csv', '.json', '.xml', '.yaml', '.yml', '.ini', '.cfg', '.conf', '.sh', '.bash', '.ipynb', '.html', '.css', '.js', '.java', '.cpp', '.c', '.h', '.hpp', '.rs', '.go', '.rb', '.php', '.sql'}
        self.binary_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.pdf', '.zip', '.tar', '.gz', '.bz2', '.exe', '.dll', '.so', '.dylib', '.o', '.a'}

    def compute_fingerprint(self, commit_sha=None):
        """Compute repository fingerprint."""
        if commit_sha:
            return commit_sha
        # Fallback: hash of file list
        all_files = sorted([str(p.relative_to(self.repo_root)) for p in self.repo_root.rglob('*') if p.is_file() and not str(p).startswith('.')])
        content = "\n".join(all_files)
        return hashlib.sha256(content.encode()).hexdigest()

    def classify_file(self, filepath):
        """Classify file as text, binary, or skip."""
     
```

... (content truncated)

