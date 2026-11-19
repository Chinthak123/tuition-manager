// Code for the "Tuition Attendance" form
frappe.ui.form.on("Tuition Attendance", {
    // refresh runs every time the form loads
    refresh(frm) {
        // Show the button only after a batch is selected
        if (frm.doc.batch) {
            frm.add_custom_button("Load Students", () => {
                // Call the Python function from Step 7
                frappe.call({
                    method: "tuition_manager.tuition_manager.doctype.tuition_attendance.tuition_attendance.get_students",
                    args: { batch: frm.doc.batch },       // send the selected batch
                    callback(r) {
                        frm.clear_table("entries");        // remove old rows
                        // add one row per student, marked Present by default
                        (r.message || []).forEach((s) => {
                            let row = frm.add_child("entries");
                            row.student = s.name;
                            row.student_name = s.student_name;
                            row.status = "Present";
                        });
                        frm.refresh_field("entries");      // redraw the table
                    },
                });
            });
        }
    },
});
