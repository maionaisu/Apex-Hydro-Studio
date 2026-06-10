## 2025-01-20 - Buddy Linking for Form Controls
**Learning:** In composite form layout widgets, explicitly linking the `QLabel` to its target `input_widget` using `setBuddy` is essential. It allows screen readers to announce the label correctly and enables keyboard mnemonic focus, improving accessibility significantly.
**Action:** Always call `QLabel.setBuddy(input_widget)` when constructing custom composite layouts like `FormRow` pairing a label with an input.
