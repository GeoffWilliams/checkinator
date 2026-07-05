APP_NAME = "checkinator"
API_VERSION = "v1"
LOG_CONFIG  = f"/etc/{APP_NAME}/log_config.json"
DEFAULT_CONFIG_FILE = f"/etc/{APP_NAME}/{APP_NAME}_config.yaml"
DEFAULT_STATE_FILE  = f"/var/lib/{APP_NAME}/{APP_NAME}_state.json"
TEST_ALARM= f"/run/{APP_NAME}/testalarm"

CSV_FIELD_TIMESTAMP = "timestamp"
CSV_FIELD_EVENT = "event"
CSV_FIELD_INTERNET_HOSTS_CHECKED = "internet hosts checked"
CSV_FIELD_LAN_HOSTS_CHECKED = "lan hosts checked"
CSV_FIELDS = [
    CSV_FIELD_TIMESTAMP, 
    CSV_FIELD_EVENT, 
    CSV_FIELD_INTERNET_HOSTS_CHECKED, 
    CSV_FIELD_LAN_HOSTS_CHECKED
]
CSV_EVENT_STARTED = "start_monitor"
CSV_EVENT_STOPPED = "stop_monitor"
CSV_EVENT_RECOVERED = "recovered"
