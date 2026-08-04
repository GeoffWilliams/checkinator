# (The) Checkinator

A future checking machine sent back through time to monitor your network!

![light](images/finished_checkinator.jpg)

![dark](images/checkinator_dark.jpg)

Click to watch a live alarm, diagnosing a real internet outage:

[![alarm thumbnail](images/alarm_thumbnail.png)](images/real_alarm.mp4)

## Features

* 3D printed terminator skull
* RGB Eyes
* Button
* Buzzer
* [PiOLED display](https://www.adafruit.com/product/3527)


## How it works

* Check internet every 1s (configurable)
* If internet is unreachable, start beeping and flashing:
     * Slowly if initial fault was at the LAN/WIFI level
     * Fast if the initial fault was at the internet level
* Once internet reachable again, beeping and flashing stops

## Cool features
* Events are logged in CSV to `/var/lib/checkinator/checkinator_events.csv` (configurable)
* Alarm test mode
* Web server for viewing/downloading the CSV file (port 8000)

## Make one

* [Build guide](docs/build.md)
* [Painting notes](docs/painting.md)
* [PCB assembly](docs/pcb_assembly.md)
* [Developer notes](docs/develop.md)

## Todo

* Do something with the OLED, perhaps "Days since last outage"
* Do something with the buttons:
     * Button B silence a running alarm
* Home Assistant integration?

## Software Installation and setup

1. Enable SPI and I2C with `raspi-config`
2. Download and Install the `.deb` file from [Releases page](https://github.com/GeoffWilliams/checkinator/releases)
3. Edit `/etc/checkinator/checkinator_config.yaml`, in `.ping.lan_hosts`, list the address of your router (replacing mine)

* [Configuration file example](/config/checkinator_config.yaml)


## Testing it out

### Logical test

```shell
# should trigger beeping and flashing
touch /run/checkinator/testalarm
```

```shell
# recovery
rm /run/checkinator/testalarm
```

### Network test
On your router, disable ICMP (or all) internet traffic for the checkinator (or entire) network. You should see fast blinking and flashing if it worked.

Allowing traffic again will silence the alarm the eyes will start blinking again.

You can also try blocking access to the router _and_ the internet on ICMP, which should result in slow flashing and beeping. This way you know your LAN/WIFI is was the first fault detected.


## Troubleshooting

### Check status
```shell
systemctl status checkinator
````

### Watch logs live

```shell
journalctl -u checkinator -f
```

