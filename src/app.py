from settings import setup, get_config
import logging
from version import version
from WS2812B import red, start_fast_wipe, start_slow_wipe, stop_rgb_wipe, blink
from buzzer import start_buzzer_fast, start_buzzer_slow, stop_buzzer
from constants import (
    TEST_ALARM, 
    CSV_FIELDS, 
    CSV_EVENT_STARTED, 
    CSV_EVENT_STOPPED,
    CSV_EVENT_RECOVERED,
)
import threading
import ping3
import time
import os
import csv
import socket
import random
from datetime import datetime, UTC
from zoneinfo import ZoneInfo
from api import start_api, stop_api
import signal
from enum import Enum, auto


class NetworkCheckResult(Enum):
    UP = auto()
    DOWN_INTERNET = auto()
    DOWN_LAN = auto()
    DOWN_TEST = auto()


logger = logging.getLogger(__name__)

alarming = False
ok_count = 0
csv_file = None
threads = {
    "leds": None,
    "buzzer": None,
    "api": None
}

running = True


def shutdown_handler(signum, frame):
    global running
    print(f"Received signal {signum}, shutting down...")
    running = False

    logger.info("Shutdown requested...")
    stop_api()
    time.sleep(1)

    logger.info("bye")    

signal.signal(signal.SIGINT, shutdown_handler)   # Ctrl+C
signal.signal(signal.SIGTERM, shutdown_handler)  # kill <pid>

# Firewalls (eg opnsense) will connection track ICMP traffic based on 
# icmp_id. ping3.ping uses a consistent icmp_id based on PID, like this:
#   thread_id = threading.get_native_id()
#   process_id = os.getpid()
#   icmp_id = zlib.crc32(f"{process_id}{thread_id}".encode()) & 0xffff
# Which means if you disable internet access on router with a firewall rule,
# new connections with a previously allowed icmp_id will continue to work 
# until the connection tracking is flushed. You can prove this on the router
# with:
#   root@OPNsense:~ # pfctl -ss | grep 8.8.8.8
#   all icmp 8.8.8.8:8 <- 10.20.86.158:55172       0:0
#   all icmp 167.179.158.61:19000 (10.20.86.158:55172) -> 8.8.8.8:8       0:0
# Above, we see a stale connection to 8.8.8.8 and the id 55172 in the place of
# a port.
# We can prove this is the case by flushing rules:
#   root@OPNsense:~ # pfctl -F state
#    2217 states cleared
# Which immediately breaks the connection. Anyway, the way to fix this is to
# directly invoke the less-friendly functions of ping3 so we can set the ID to
# something random directly, so that we can tell immediately if someone goofs
# the firewall rules
def ping_random_id(dest_addr, timeout=4, size=56):
    icmp_id = random.randint(0, 0xffff)
    with socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP) as sock:
        try:
            sock.settimeout(timeout)
            ping3.send_one_ping(sock=sock, dest_addr=dest_addr, icmp_id=icmp_id, seq=0, size=size)
            delay = ping3.receive_one_ping(sock=sock, icmp_id=icmp_id, seq=0, timeout=timeout)
        except Exception as e:
            logger.debug("caught and ignored ping error: %s", e)
            # typically means timeout
            return None

    return delay  # seconds



def check_network():
    # create this file to test the alarm. To disarm, delete the file
    # and the alarm will off when internet is next checked OK
    if os.path.isfile(TEST_ALARM):
        logger.info("testalarm file exists at %s, delete to silence", TEST_ALARM)
        return NetworkCheckResult.DOWN_TEST

    # First check if we can reach the internet - if we can, then great,
    # that implies that pinging our local router would also work, and 
    # that our wifi is working, since both of those are needed for the
    # internet test to work
    for host in get_config().ping.internet_hosts:
        result = ping_random_id(host, timeout=get_config().ping.timeout)
        if result is not None:
            # if any is good, internet is up
            logger.debug("ping internet OK host=%s", host)
            return NetworkCheckResult.UP

    logger.info("internet outage, checking LAN...")    
    # If still here, lets do one final check against our lan_hosts which
    # should just be the router. If our router/wifi is down, then of course
    # our internet connections will fail, and this is are our own problem 
    # to deal with
    status_to_return = NetworkCheckResult.DOWN_LAN
    for host in get_config().ping.lan_hosts:
        result = ping_random_id(host, timeout=get_config().ping.timeout)
        if result is not None:
            # if any is good, then our LAN/wifi is working and we have 
            # confirmed our ISP is down
            logger.debug("ping lan OK host=%s", host)
            status_to_return = NetworkCheckResult.DOWN_INTERNET
            break

    logger.info("internet outage, cause=%s", status_to_return.name)    
    return status_to_return

def alarm(check_result):
    global alarming

    if not alarming:
        if check_result == NetworkCheckResult.DOWN_LAN:
            f_led = start_slow_wipe
            f_buzzer = start_buzzer_slow
        else:
            f_led = start_fast_wipe
            f_buzzer = start_buzzer_fast

        logger.warning("alarm")
        threads["leds"] = threading.Thread(target=f_led)
        threads["leds"].start()
        threads["buzzer"] = threading.Thread(target=f_buzzer)
        threads["buzzer"].start()
        alarming = True

def ok():
    global ok_count

    if get_config().eyes.blink.enabled:
        if ok_count % get_config().eyes.blink.every == 0:
            blink(get_config().eyes.blink.off_interval)
    else:
        red()
    
    ok_count += 1
    # log every minute-ish in debug mode if internet is up
    if ok_count % 60 == 0:
        logger.debug("ok")

def cleanup_thread(name):
    if threads[name] is not None and threads[name].is_alive():
        threads[name].join()
        threads[name] = None

def disarm():
    global alarming

    stop_buzzer()
    stop_rgb_wipe()
    alarming = False

    cleanup_thread("buzzer")
    cleanup_thread("leds")
    

    logger.debug("alarm off")


def csv_event(event):
    if csv_file:
        event_time = datetime.now(ZoneInfo(get_config().ping.csv_timezone))
        event_time_str = event_time.replace(microsecond=0).isoformat()

        with open(csv_file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                event_time_str,
                event,
                get_config().ping.internet_hosts,
                get_config().ping.lan_hosts
            ])


def init_csv():
    """Create the file with headers if it doesn't exist yet."""
    logger.debug("CSV event logging enabled, file=%s", csv_file)
    file_exists = os.path.isfile(csv_file)
    if not file_exists:
        with open(csv_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_FIELDS)


if __name__ == "__main__":
    setup()
    logger.debug("Debug mode enabled")

    if get_config().ping.csv_file:
        csv_file = get_config().ping.csv_file
        init_csv()

    logger.info("Starting Checkinator v%s", version)
    csv_event(CSV_EVENT_STARTED)
    
    if get_config().http.enabled:
        logger.info("HTTP API enabled")
        threads["api"] = threading.Thread(target=start_api)
        threads["api"].start()

    while running:
        # always log the result if there is some outage
        check_result = check_network()
        if check_result != NetworkCheckResult.UP:
            csv_event(check_result.name)

        # recovered from outage
        if alarming and check_result == NetworkCheckResult.UP:
            logger.info("internet outage recovered")
            disarm()
            csv_event(CSV_EVENT_RECOVERED)

        # steady/blinking eyes if OK, otherwise start buzzing and beeping!
        if check_result == NetworkCheckResult.UP:
            ok()
        else:
            alarm(check_result)

        # sleep between tests...
        time.sleep(get_config().ping.interval)

    csv_event(CSV_EVENT_STOPPED)
    if threads["api"]: 
        threads["api"].join() 
    logger.info("exited cleanly")