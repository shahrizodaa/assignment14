def create_staff_dict(staff_list):
    staff_dict = {}
    for item in staff_list:
        staff_dict[item['emp_id']] = item['department']
    return staff_dict


def audit_submissions(staff_dict, submitted_ids):
    staff_ids = set(staff_dict.keys())
    submitted_set = set(submitted_ids)

    missing_timesheets = staff_ids - submitted_set
    invalid_ids = submitted_set - staff_ids

    return missing_timesheets, invalid_ids


def format_reminders(staff_dict, missing_set):
    reminders = [
        f"REMINDER: Staff #{emp_id} ({staff_dict[emp_id]})"
        for emp_id in missing_set
    ]
    return sorted(reminders)

staff = [
    {'emp_id': 101, 'department': "Sales"},
    {'emp_id': 102, 'department': "IT"},
    {'emp_id': 103, 'department': "HR"}
]

submitted = [101, 103, 500]

staff_dict = create_staff_dict(staff)
missing, invalid = audit_submissions(staff_dict, submitted)
report = format_reminders(staff_dict, missing)

print("Missing Timesheets:", missing)
print("Invalid IDs:", invalid)
print("Report:", report)


