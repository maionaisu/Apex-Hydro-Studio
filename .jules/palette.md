## 2025-02-13 - [A11y fixes for custom widgets]
**Learning:** Custom layout widgets like FormRow require explicit QLabel.setBuddy() for screen readers to properly associate the text with the form element. Additionally, screen readers handle emojis poorly, so dynamically setting accessible names by stripping emojis on `setText` is a critical pattern for elements with status icons.
**Action:** Always implement explicit setBuddy connections in custom form row components, and ensure dynamic elements with emojis override `setText` to maintain a clean accessible name.
