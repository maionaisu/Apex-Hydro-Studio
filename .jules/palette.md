## 2024-05-24 - Explicit setBuddy in PyQt6 Custom Layouts
**Learning:** In PyQt6, when creating composite form controls (e.g., pairing a `QLabel` with an input widget in a custom layout like `QHBoxLayout`), screen readers and keyboard mnemonics do not automatically link the label to the input.
**Action:** Always explicitly link them using `QLabel.setBuddy(input_widget)`. This ensures accessibility tools correctly announce the label for the given input field and enables keyboard mnemonic focus.
