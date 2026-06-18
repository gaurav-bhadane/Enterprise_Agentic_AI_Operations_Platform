from database.incident_repository import (
    get_all_incidents
)

rows = get_all_incidents()

for row in rows:

    print(row)