"""
Persistent JSON-based cache for enriched candidate profiles.

Each candidate key maps to one file: backend/data/enrichment_cache/{key}.json
Atomic writes (write-then-rename via tempfile) prevent partial/corrupt reads
on interrupt. No external dependencies; pure file I/O + timestamps.
"""

import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional


class CacheStore:
    """File-backed cache for enriched candidate profiles."""

    def __init__(self, cache_dir: str = "backend/data/enrichment_cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _file_path(self, key: str) -> Path:
        return self.cache_dir / f"{key}.json"

    @staticmethod
    def make_key(name: str, company: str, title: str) -> str:
        """Identical scheme to enrichment.EnrichmentCache.make_key so a
        CacheStore and an EnrichmentCache never disagree on a candidate's
        key when used interchangeably as CandidateEnricher's cache_store."""
        raw = "|".join(
            (name or "").strip().lower().split()
        ) + "|" + "|".join(
            [(company or "").strip().lower(), (title or "").strip().lower()]
        )
        return hashlib.sha256(raw.encode()).hexdigest()

    def get(self, key: str) -> Optional[Dict]:
        """Retrieve cached enriched profile by key. Returns None if not found."""
        path = self._file_path(key)
        if not path.exists():
            return None
        data = json.loads(path.read_text())
        return data.get("enriched_profile")

    def set(self, key: str, value: Dict) -> None:
        """Store enriched profile with timestamp. Atomic write."""
        payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "enriched_profile": value,
        }
        tmp_path = self._file_path(key).with_suffix(".json.tmp")
        tmp_path.write_text(json.dumps(payload, indent=2))
        tmp_path.replace(self._file_path(key))

    def exists(self, key: str) -> bool:
        """Check if key exists in cache."""
        return self._file_path(key).exists()

    def clear_all(self) -> None:
        """Delete entire cache directory."""
        if self.cache_dir.exists():
            shutil.rmtree(self.cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
