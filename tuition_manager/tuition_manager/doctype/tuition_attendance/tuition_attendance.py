import frappe                               # Frappe's main library
from frappe.model.document import Document  # base class for all DocTypes


class TuitionAttendance(Document):
    # validate() runs automatically every time the form is saved
    def validate(self):
        # Look for another attendance record with the same batch and date
        exists = frappe.db.exists(
            "Tuition Attendance",
            {
                "batch": self.batch,                          # same batch
                "attendance_date": self.attendance_date,      # same date
                "name": ["!=", self.name],                    # ignore this record itself
            },
        )
        # If one exists, stop the save and show an error
        if exists:
            frappe.throw("Attendance for this batch and date already exists")


# @frappe.whitelist() makes this function callable from the browser (JavaScript)
@frappe.whitelist()
def get_students(batch):
    # Return all active students of the selected batch
    return frappe.get_all(
        "Tuition Student",
        filters={"batch": batch, "status": "Active"},   # only active students in this batch
        fields=["name", "student_name"],                 # only the columns we need
        order_by="student_name asc",                     # alphabetical order
    )
