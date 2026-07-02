## 2024-05-24 - Accessibility for Custom Composite Layouts
**Learning:** Screen readers and keyboard navigation (mnemonics) fail to associate labels with inputs when they are grouped within custom layouts like `QHBoxLayout` or `QGridLayout` unless explicitly linked.
**Action:** Always call `QLabel.setBuddy(input_widget)` when pairing labels and inputs in non-form layouts (like `FormRow` or grid dashboards). Ensure the argument is a `QWidget`, not a layout object, to prevent PyQt6 critical errors.
