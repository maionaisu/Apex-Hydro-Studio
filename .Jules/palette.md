## 2024-06-09 - Accessible FormRow Label Linking
**Learning:** When pairing a `QLabel` with an input widget in a custom composite layout like `FormRow` (which uses `QHBoxLayout`), screen readers and keyboard mnemonics require an explicit link. Without it, the input lacks context for assistive technologies.
**Action:** Always explicitly use `lbl.setBuddy(input_widget)` when pairing labels with inputs in non-form layouts to ensure proper accessibility association.
