# Data Dictionary

All fields are synthetic and safe for public use.

## customer_engagement.csv
| Column | Type | Description |
| --- | --- | --- |
| customer_id | text | Synthetic customer identifier |
| country | text | Country name |
| city | text | City name |
| channel | text | Acquisition channel |
| device_type | text | Device type |
| visits_30d | integer | Visits in last 30 days |
| events_30d | integer | Events in last 30 days |
| last_event_days_ago | integer | Days since last event |
| avg_event_value | real | Average event value |
| converted | integer | Target label (0 or 1) |
