## 2024-05-24 - Accessible Emojis for Dynamic UI Widgets
**Learning:** Screen readers struggle with emojis present in dynamic widgets, such as the `ModernButton` loading state. Furthermore, setting `accessibleName` only upon instantiation will not persist when the widget text is updated at runtime.
**Action:** Strip emojis from dynamic widget texts utilizing precise Unicode ranges when assigning an `accessibleName`. Override the `setText()` method to recalculate and synchronously re-apply the accessible name to correctly track state changes.
