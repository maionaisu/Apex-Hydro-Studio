## 2024-05-15 - [FormRow Accessibility Pattern]
**Learning:** `FormRow` uses a custom `QHBoxLayout` to group a `QLabel` and an input widget, but misses the crucial `setBuddy()` call. Unlike `QFormLayout.addRow`, custom layouts do not automatically create buddy relationships, breaking screen reader associations and keyboard mnemonics (alt+key).
**Action:** When creating custom composite layouts mapping labels to inputs (like `FormRow`), always explicitly call `lbl.setBuddy(input_widget)` to ensure full accessibility.
