## 2025-06-12 - Synchronizing Accessible Name for Dynamic PyQt Widgets
**Learning:** Screen readers struggle with emojis. Dynamic widgets whose text changes during runtime need their accessible name synced.
**Action:** Override the `setText()` method to recalculate and re-apply the accessible name using a specific regex to strip emojis.