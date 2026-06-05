## 2024-05-24 - [Accessible Forms]
**Learning:** In PyQt6, `QFormLayout.addRow("String", widget)` automatically creates a label and sets the buddy. However, `QFormLayout.addRow(QLabel, widget)` does NOT auto-set the buddy. You must manually call `label.setBuddy(widget)` when passing pre-existing `QLabel` instances to ensure proper screen reader support. `setBuddy` strictly requires a `QWidget` instance as its argument. Attempting to pass a layout object (e.g., `QHBoxLayout`, `QVBoxLayout`) to `setBuddy()` will cause a critical runtime regression.
**Action:** Always explicitly link composite form controls in PyQt6 by applying `.setBuddy(widget)` to the `QLabel` that describes it.

## 2024-05-25 - [Dynamic Accessible Names]
**Learning:** When creating dynamic PyQt6 widgets whose text changes during runtime (such as loading states that might contain emojis), the accessible name will not update automatically. Screen readers may struggle with emojis.
**Action:** Override the `setText()` method in custom widgets to recalculate and re-apply the accessible name to keep it synchronized with the visible text, making sure to strip out problematic emojis via targeted `re` substitution so screen readers pronounce it correctly.
