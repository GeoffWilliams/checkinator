# Developer Docs


## Building .deb 

* Requires podman and runs on Linux PC or CI: `./build.sh`
* Debian requires correctly formatted changelog to build
* Match the version number in debian build scripts with version.py

Pi Zero (v1) hardware is 32 bit only, so build with:

```shell
ARCH=armhf ./build.sh
```

And be sure to install the `armhf` version, not `arm64`.

## Raspberry Pi Setup

### Python

Random stuff for i2c debugging and libraries for python to use:

```shell
sudo apt install i2c-tools libopenjp2-7
```

### Display

Test pioled registered on i2c:

```
(venv) geoff@checkinator:~/checkinator $ sudo i2cdetect -y 1
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- -- -- -- -- 
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
30: -- -- -- -- -- -- -- -- -- -- -- -- 3c -- -- -- 
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
70: -- -- -- -- -- -- -- -- 
```

Test the OLED works:

```shell
python hardware_test/pioled.py
```

### WS2812

Run the test program as root (does NOT play nice with venvs)

```shell
sudo -s
. ./venv/bin/activate
python hardware_test/WS2812B.py 
```

### Buttons

todo


## Dependency upgrades

On a pi or in emulator, with the venv activated, first get the list of outdated packages:

```shell
pip list --outdated
```

Update each library, as required. Eg:

```shell
pip install --upgrade setuptools
```

Dump the installed packages:

```shell
pip freeze > requirements.txt
```

Now just copy-paste the updated `requirements.txt` into this repository and rebuild the `.deb`.
