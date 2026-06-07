## 2026-06-07 - Accessibility for composite input widgets
**Learning:** In PyQt6, when creating composite form controls (e.g., pairing a QLabel with an input widget in a custom layout), the layout does not implicitly link the label to the input. We must manually call `QLabel.setBuddy(input_widget)`.
**Action:** Always explicitly link composite form labels using `setBuddy` to ensure accessibility tools correctly announce the label and enable keyboard mnemonic focus.
