# Checkinator HAT (PCB) assembly instructions

## Components
* 3x 1K Ohm resistors
* 1x 470 Ohm resistor
* 1x [Logic Level Converter Bi-Directional](https://core-electronics.com.au/logic-level-converter-bidirectional.html)
* 1x [GPIO 40 pin female header](https://core-electronics.com.au/gpio-header-for-raspberry-pi-b-2x20-female-header.html)
* [Male Pin Headers 2.54mm](https://core-electronics.com.au/male-pin-header-2-54mm-1x40.html) - cut as needed
* [Female Header Pins 2.54mm (1x20)](https://core-electronics.com.au/0-100-2-54-mm-female-header-1x20-pin-straight.html) - cut as needed

## Obtaining a PCB

I have 4 spare PCBs if anyone wants one, otherwise your welcome to fabricate your own. See the files in [`/kicad`](/kicad) directory for this.


## Assembly

**Google soldering tutorials if you're also a beginner**

1. Cut and solder female headers to underside of logic level converter. This will allow you to remove it easily if needed
2. Solder components to PCB, according to schematic
    1. 4x Resistors (top)
    2. Pin headers (top)
    3. Female GPIO connector (bottom)

![schematic](../images/checkinator_schematic.png)

Cleanup any leftover flux with isopropyl alcohol and inspect the board, then push the logic level converter into place, according to schematic

If everything looks good, the HAT can be attached to the Raspberry Pi Zero by pushing the male and female GPIO headers together firmly

![assembled PCB](../images/assembled_pcb.jpg)