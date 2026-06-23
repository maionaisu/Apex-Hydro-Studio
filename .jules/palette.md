## 2024-06-23 - Custom Layout Buddy Linking
**Learning:** Custom composite layouts (like QHBoxLayout with a label and input) do not automatically link the label to the input for accessibility. This breaks screen reader association and keyboard focus.
**Action:** Always explicitly use `QLabel.setBuddy(input_widget)` when pairing a label with an input in a custom widget or layout.
