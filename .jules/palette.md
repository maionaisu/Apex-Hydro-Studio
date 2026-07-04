## 2024-07-04 - [Buddy Links in Composite Forms]
**Learning:** When creating composite form controls in PyQt6 (like a QLabel and input inside a QHBoxLayout), explicit `QLabel.setBuddy(widget)` is required for accessibility tools to link them. Without it, screen readers might not announce the label when focusing the input.
**Action:** Always explicitly set buddy widgets in custom composite UI components.
