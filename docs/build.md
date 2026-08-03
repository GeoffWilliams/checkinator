## Checkinator build guide

> "I think there is a world market for maybe five checkinators."

_Geoff Williams, 2026_

## Parts List

### 3D printed skull
* 1x [Checkinator T800 bust](https://www.printables.com/model/1709527-the-checkinator-t800-led-bust). [Painting](painting.md) highly recommended.

### Electronics
* 1x [Raspberry Pi Zero W](https://www.raspberrypi.com/products/raspberry-pi-zero-w/)/[Raspberry Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) - must already have [male GPIO headers](https://core-electronics.com.au/male-pin-header-2-54mm-2x20.html) soldered
* 1x [Assembled checkinator PCB](pcb_assembly.md)
* 2x [LED - RGB Addressable WS2812 PTH 5mm Diffused](https://core-electronics.com.au/led-rgb-addressable-pth-5mm-diffused-5-pack.html)
* 2x [Momentary Switch](https://core-electronics.com.au/momentary-button-panel-mount-black.html) (any)
* 1x [PiOLED](https://core-electronics.com.au/adafruit-pioled-128x32-monochrome-oled-add-on-for-raspberry-pi.html)
* 1x passive buzzer

### Cables and misc
* [Female - female jumper wires (dupont)](https://core-electronics.com.au/premium-female-female-jumper-wires-40-x-12-300mm.html)
* Heat-shrink tubing
* 1x Micro USB-B power cable
* 4x Self-adhesive rubber feet

## Hardware preparation

![hardware preparation](../images/hardware_preparation.jpg)

### Buttons and buzzer

1. Strip ends of 2 female jumper connectors
2. Solder to contacts
3. Cover with heat-shrink tubing and shrink with a lighter

### RGB Addressable WS2812 (eyes)

First, a word of caution:

* These are not simple LEDs. Read the [datasheet](https://core-electronics.com.au/attachments/localcontent/COM-12877_37415e87ecc.pdf) carefully to understand how they work.
* Check connections carefully and wear safety glasses for first power-on. These LEDs can explode if incorrectly wired:

![whoops](../images/ws2812_exploded.jpg)

The [logic level switcher](https://core-electronics.com.au/logic-level-converter-bidirectional.html) converts the 3.3V signal from Raspberry Pi to the 5V the LEDs need. It fits neatly into place on the Checkinator PCB and its inputs and outputs are all routed for you in the PCB already.

To wire up the LEDS you will need to make a custom dupont cable:

* The eyes need to be daisy chained together with the `DOUT` of the first eye used as the `DIN` of the second
* `VDD` and `GND` can be split directly from the header on the board
* You only need to re-crimp one end of the female jumpers. The LED legs can be trimmed and inserted into the female sockets, then sealed in-place with heat-shrink tubing
* Make sure to leave enough slack cable between eyes to allow them to fit in the individual eye sockets

![cable schematic](../images/ws2812_cable.png)

## Hardware assembly

The remaining assembly is just to plugin cables to the checkinator HAT according to the schematic:

![schematic](../images/checkinator_schematic.png)


1. Connect the OLED with 6x female jumper cables
2. Connect 2x buttons to their headers
3. Connect the buzzer
4. Connect the LED eyes

Your fully assembled "brain" should look like this, but with the connectors pushed all the way in.

![assembled checkinator](../images/assembled_checkinator.jpg)

You should test the software and Raspberry Pi at this point. If everything works, install it into the skull:

1. Insert USB power cable through base of spine and pull through
2. Connect power cable to Rasbperry Pi Zero
3. Drop buzzer into the bottom of the void
4. Push each of the eyes into their sockets from the inside of the skull. Mine fit loosely without needing any glue
5. Make sure all connectors firmly attached, then insert Raspberry Pi into skull
6. Buttons and OLED hang casually out of the skull
7. Top of skull is rested on top with cables hanging out to one side

The finished result, powered on with Internet up:
![finished checkinator](../images/finished_checkinator.jpg)

## Raspberry Pi OS setup

Use Raspberry Pi Imager to burn an image, make sure to setup WIFI, SSH, etc

After booting, login to the Pi over SSH, then:

* `sudo raspi-confi` and enable SPI and I2C
* `sudo apt update && sudo apt full-upgrade`

## Power button

Configure `gpio-shutdown` in `/boot/firmware/config.txt`:

```
# or use 24 for the other button
dtoverlay=gpio-shutdown,gpio_pin=23
```

This OS will detect the button press and shutdown automatically after the next reboot.

## Checkinator software

See main [README.md](../README.md)