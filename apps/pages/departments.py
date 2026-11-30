"""Company-specific departments. Registration and profile only accept these.

Add new partner companies as keys in COMPANY_DEPARTMENTS with their list of offices.
"""

COMPANY_DEPARTMENTS = {
    "Municipality of Carmen": [
        "Office of the Mayor",
        "Budgeting Office",
        "Human Resources",
    ],
}

DEPARTMENTS = [
    dept
    for depts in COMPANY_DEPARTMENTS.values()
    for dept in depts
]