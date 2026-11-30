

db_list = ["Stops", "Routes", "Trips"]
db_list_lower = [x.lower() for x in db_list]
db_error_msg = 'Invalid database name. Valid names: "' + '" ,"'.join(db_list) + '"'

#Validate the database name (raise an error if it's not in the list)
#acceptable values for db_name: "Stops", "Routes", "Trips"
def validate_db_name(db_name: str) -> None:
    if not db_name.lower() in db_list_lower:
        raise ValueError(db_error_msg)

#validate the database and field names (raise an error if it's not in the list)
def validate_db_field_name(db_name: str, field_name: str) -> None:
    from get_data import get_columns
    cols = get_columns(db_name)#should raise ValueError here if it doesn't exist
    cols_lower = [x.lower() for x in cols]
    field_name_lower = field_name.lower()
    if field_name_lower not in cols_lower:
        raise ValueError('Invalid column name. Valid names: "' + '" ,"'.join(cols) + '"')