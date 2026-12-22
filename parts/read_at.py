from datetime import datetime, timedelta, timezone

BOSTON_TIME = timezone(timedelta(hours=-5))    # in winter


# Card: when was this read?
# datetime.fromtimestamp(iss["timestamp"], BOSTON_TIME) turns the number into a time
def read_at(iss):
    return ""
