## 2024-05-18 - [Accessibility: Emojis and PyQt6 Screen Readers]
**Learning:** Screen readers struggle with emojis. Stripping them via regex on custom PyQt6 components like `ModernButton` makes buttons much more accessible.
**Action:** Always check and strip emojis using precise unicode blocks in `setAccessibleName`.
