REQUIRED_COLUMNS = [
    "Address",
    "Missed Pickup Date",
    "Driver",
    "Route"
]

def validate_csv_structure(df):
    missing = []

    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            missing.append(col)

    return {
        "is_valid": len(missing) == 0,
        "missing_columns": missing
    }
