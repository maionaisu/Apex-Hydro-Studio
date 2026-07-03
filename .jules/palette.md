## 2025-03-09 - Ensure Explicit Buddy Linking in Custom Layouts
**Learning:** When creating composite form controls in PyQt6 (e.g., pairing a `QLabel` with an input widget in a custom layout like `FormRow`), accessibility tools and keyboard mnemonics fail to automatically associate the label with the input.
**Action:** Always explicitly link them using `QLabel.setBuddy(input_widget)` in custom components like `FormRow`. Ensure the target is a valid `QWidget`.
