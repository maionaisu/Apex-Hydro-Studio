## 2025-06-11 - [Accessibility] Explicit buddy linking in composite layouts
**Learning:** When creating composite form controls in PyQt6 (e.g., pairing a `QLabel` with an input widget in a custom layout like QHBoxLayout), they must be explicitly linked using `QLabel.setBuddy(input_widget)`. This ensures accessibility tools correctly announce the label for the given input field and enables keyboard mnemonic focus.
**Action:** Always add `setBuddy` when building custom label+input wrapper widgets.
