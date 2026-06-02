from datetime import datetime, timedelta

def get_trip_end_date(start_date: str, days: int):
    
    start = datetime.strptime(start_date, "%Y-%m-%d")
    
    end = start + timedelta(
        days = days-1
    )

    return end.strftime("%Y-%m-%d")
