# Tuition Manager

A simple app built on the Frappe framework to manage a tuition center:
students, batches, daily attendance, and monthly fees.

## Features
- Batches with a monthly fee
- Student records linked to a batch (fee fills in automatically)
- Daily attendance with a "Load Students" button
- Monthly fee tracking with automatic balance and status (Unpaid, Partly Paid, Paid)
- Duplicate protection for attendance and fees
- Pending Fees report

## Install
bench get-app https://github.com/Chinthak123/tuition-manager
bench --site yoursite install-app tuition_manager

## Screenshots
<img width="850" height="571" alt="Screenshot 2026-11-28 153234" src="https://github.com/user-attachments/assets/c92b1153-b54a-460b-bef3-2a9fe4ac47c0" />
<img width="1681" height="747" alt="Screenshot 2026-11-28 153336" src="https://github.com/user-attachments/assets/fdb3b95d-8713-4026-81e9-491ebb72a781" />
<img width="1642" height="536" alt="Screenshot 2026-11-28 153351" src="https://github.com/user-attachments/assets/1fabb0c9-bc7f-40fc-9be4-9707d5e6e0f4" />


## Built with
Frappe Framework (Python, JavaScript, MariaDB)

## License
GPL-3.0
