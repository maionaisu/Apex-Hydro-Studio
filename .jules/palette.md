## 2025-01-01 - Dynamic ARIA Labeling on Stateful Components
**Learning:** Screen readers struggle with emojis, and for UI components like `ModernButton` that dynamically change state (e.g., loading states), the accessible name must be explicitly re-calculated and synchronized on every text update.
**Action:** When adding accessible names to dynamic PyQt6 widgets with emojis, explicitly override the `setText()` method to strip emojis and re-apply the accessible name to ensure screen readers always announce the correct state.
