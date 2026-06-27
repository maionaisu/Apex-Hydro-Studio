## 2024-10-25 - Screen Reader Compatibility for Dynamic Buttons
**Learning:** Screen readers struggle with emojis commonly used in PyQt6 buttons, and dynamic text changes (like loading states) can cause the accessible name to fall out of sync with the visible text.
**Action:** Strip emojis from `setAccessibleName()` using a targeted Unicode regex and override the `setText()` method on custom widgets to recalculate and re-apply the accessible name automatically.

## 2024-10-25 - Mnemonic Focus in Custom Layouts
**Learning:** When pairing a QLabel with an input widget in a custom composite layout (e.g., QHBoxLayout), accessibility tools and keyboard mnemonics do not automatically link them, unlike in QFormLayout.
**Action:** Always explicitly link composite form controls using `QLabel.setBuddy(input_widget)` to ensure screen readers announce the label and keyboard focus works correctly.
