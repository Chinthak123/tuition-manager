import frappe                               # Frappe's main library
from frappe.model.document import Document  # base class for all DocTypes
from frappe.utils import flt                # safely converts values to decimal numbers


class TuitionFee(Document):
    # validate() runs automatically every time the form is saved
    def validate(self):
        amount = flt(self.amount)           # fee amount (0 if empty)
        paid = flt(self.paid_amount)        # amount paid so far (0 if empty)

        # Stop the save if the student paid more than the fee
        if paid > amount:
            frappe.throw("Paid Amount cannot be more than the Fee Amount")

        # Balance = what is still left to pay
        self.balance = amount - paid

        # Set the status automatically from the amounts
        if paid == 0:
            self.status = "Unpaid"          # nothing paid
        elif self.balance == 0:
            self.status = "Paid"            # fully paid
        else:
            self.status = "Partly Paid"     # some paid, some left

        # Look for another fee record for the same student, month and year
        exists = frappe.db.exists(
            "Tuition Fee",
            {
                "student": self.student,
                "month": self.month,
                "year": self.year,
                "name": ["!=", self.name],  # ignore this record itself
            },
        )
        # If one exists, stop the save and show an error
        if exists:
            frappe.throw(f"Fee for {self.month} {self.year} already exists for this student")
