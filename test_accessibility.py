import sys
from PyQt6.QtWidgets import QApplication, QLineEdit, QLabel
from ui.components.core_widgets import FormRow

app = QApplication(sys.argv)
input_widget = QLineEdit()
form_row = FormRow("Test Label", input_widget)
lbl = form_row.findChild(QLabel)

# Verify the buddy is set
assert lbl.buddy() == input_widget, "Buddy is not correctly set for the input widget."
print("Test passed: buddy correctly linked.")
