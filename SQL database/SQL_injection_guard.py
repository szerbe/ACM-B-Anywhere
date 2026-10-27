#Validate the database name
#acceptable values for db_name: "Stops", "Routes", "Trips"
def validate_db_name(db_name: str) -> None:
    if not db_name in ["Stops", "Routes", "Trips"]:
            raise ValueError('Invalid database name. Valid names are "Stops", "Routes", and "Trips".')
def validate_field_name(field_name: str) -> None: