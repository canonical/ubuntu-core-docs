---
myst:
  html_meta:
    description: Ubuntu Core testing platforms. Supported devices and images for testing and development on various hardware.
---

(reference-testing-platforms)=
# Testing platforms

These images are a great way to quickly get started with Ubuntu Core and to explore Ubuntu Core's features and evaluate its potential. Canonical produces official images for the following platforms:

| Platform / model name    | Model links   | Image links |
|--------------------------|-------------------|-----------|
| **Generic x86**<br /> `ubuntu-core-26` <br /> `ubuntu-core-24` <br /> `ubuntu-core-22` <br /> `ubuntu-core-20` <br /> | [core-26-amd64][26-amd64-model] <br /> [core-24-amd64][24-amd64-model] <br />  [core-22-amd64][22-amd64-model] <br /> [core-20-amd64][20-amd64-model] <br /> | [core-26-amd64][26-amd64] <br /> [core-24-amd64][24-amd64] <br />  [core-22-amd64][22-amd64] <br /> [core-20-amd64][20-amd64] <br /> |
| **Raspberry Pi 5**   <br /> `ubuntu-core-26-pi` <br /> `ubuntu-core-24-pi` <br /> |  [core-26-pi-arm64][26-pi-arm64-model] <br /> [core-24-pi-arm64][24-pi-arm64-model] <br /> | [core-26-pi-arm64][26-pi-arm64] <br /> [core-24-pi-arm64][24-pi-arm64] <br /> |
| **Raspberry Pi 4**   <br /> `ubuntu-core-26-pi` <br /> `ubuntu-core-24-pi` <br /> `ubuntu-core-22-pi`<br />`ubuntu-core-20-pi` <br /> | [core-26-pi-arm64][26-pi-arm64-model] <br /> [core-24-pi-arm64][24-pi-arm64-model] <br /> [core-22-pi-armhf][22-pi-armhf-model] <br /> [core-22-pi-arm64][22-pi-arm64-model] <br /> [core-20-pi-armhf][20-pi-armhf-model] <br /> [core-20-pi-arm64][20-pi-arm64-model] <br />  <br />|  [core-26-pi-arm64][26-pi-arm64] <br /> [core-24-pi-arm64][24-pi-arm64] <br /> [core-22-pi-armhf][22-pi-armhf] <br /> [core-22-pi-arm64][22-pi-arm64] <br /> [core-20-pi-armhf][20-pi-armhf] <br /> [core-20-pi-arm64][20-pi-arm64] <br />  <br /> |
| **Raspberry Pi 3, CM3 and Zero 2 W** <br /> `ubuntu-core-22-pi`<br /> `ubuntu-core-20-pi` <br /> | [core-22-pi-armhf][22-pi-armhf-model] <br /> [core-22-pi-arm64][22-pi-arm64-model] <br /> [core-20-pi-armhf][20-pi-armhf-model] <br /> [core-20-pi-arm64][20-pi-arm64-model] <br /> | [core-22-pi-armhf][22-pi-armhf] <br /> [core-22-pi-arm64][22-pi-arm64] <br /> [core-20-pi-armhf][20-pi-armhf] <br /> [core-20-pi-arm64][20-pi-arm64] <br />  |
| **Raspberry Pi 2** <br /> `ubuntu-core-22-pi`<br /> `ubuntu-core-20-pi` <br /> | [core-22-pi-armhf][22-pi-armhf-model] <br /> [core-20-pi-armhf][20-pi-armhf-model] | [core-22-pi-armhf][22-pi-armhf] <br /> [core-20-pi-armhf][20-pi-armhf] |
| **MediaTek Genio** <br /> `ubuntu-core-24-genio` <br /> `ubuntu-core-22-genio` <br />| [core-24-genio-arm64][24-genio-arm64-model] <br /> [core-22-genio-arm64][22-genio-arm64-model] <br />| [core-24-genio-arm64][ubuntu-core-24-genio-arm64] <br /> [core-22-genio-arm64][ubuntu-core-22-genio-arm64] <br />|
| **NVIDIA Tegra Jetson** <br /> `core-22-tegra-jetson` <br />| [core-22-tegra-jetson][22-tegra-jetson-model] <br />| [core-22-tegra-jetson][ubuntu-core-22-tegra-jetson] <br />|

**Ubuntu Core 26** (UC26) images are available from:</br>
[http://cdimage.ubuntu.com/ubuntu-core/26/stable/current/](http://cdimage.ubuntu.com/ubuntu-core/26/stable/current/)

**Ubuntu Core 24** (UC24) images are available from:</br>
[http://cdimage.ubuntu.com/ubuntu-core/24/stable/current/](http://cdimage.ubuntu.com/ubuntu-core/24/stable/current/)

**Ubuntu Core 22** (UC22) images are available from:</br>
[http://cdimage.ubuntu.com/ubuntu-core/22/stable/current/](http://cdimage.ubuntu.com/ubuntu-core/22/stable/current/)

**Ubuntu Core 20** (UC20) images are available from:</br>
[http://cdimage.ubuntu.com/ubuntu-core/20/stable/current/](http://cdimage.ubuntu.com/ubuntu-core/20/stable/current/)


Ubuntu community members also work with, and produce, images for other platforms and CPUs. Refer to these individual projects for more information on what other unofficial images might work for your use cases.

<!-- LINKS -->

[26-pi-arm64]:  https://cdimage.ubuntu.com/ubuntu-core/26/stable/current/ubuntu-core-26-arm64+raspi.img.xz
[26-amd64]:     https://cdimage.ubuntu.com/ubuntu-core/26/stable/current/ubuntu-core-26-amd64.img.xz
[24-pi-arm64]:  https://cdimage.ubuntu.com/ubuntu-core/24/stable/current/ubuntu-core-24-arm64+raspi.img.xz
[24-amd64]:     https://cdimage.ubuntu.com/ubuntu-core/24/stable/current/ubuntu-core-24-amd64.img.xz
[22-pi-armhf]:  https://cdimage.ubuntu.com/ubuntu-core/22/stable/current/ubuntu-core-22-armhf+raspi.img.xz
[22-amd64]:     https://cdimage.ubuntu.com/ubuntu-core/22/stable/current/ubuntu-core-22-amd64.img.xz
[22-pi-arm64]:  https://cdimage.ubuntu.com/ubuntu-core/22/stable/current/ubuntu-core-22-arm64+raspi.img.xz
[20-pi-armhf]:  https://cdimage.ubuntu.com/ubuntu-core/20/stable/current/ubuntu-core-20-armhf+raspi.img.xz
[20-amd64]:     https://cdimage.ubuntu.com/ubuntu-core/20/stable/current/ubuntu-core-20-amd64.img.xz
[20-pi-arm64]:  https://cdimage.ubuntu.com/ubuntu-core/20/stable/current/ubuntu-core-20-arm64+raspi.img.xz

[26-pi-arm64-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-26-pi-arm64.json
[26-amd64-model]:     https://github.com/canonical/models/blob/main/ubuntu-core-26-amd64.json
[24-pi-arm64-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-24-pi-arm64.json
[24-amd64-model]:     https://github.com/canonical/models/blob/main/ubuntu-core-24-amd64.json
[22-pi-armhf-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-22-pi-armhf.json
[22-amd64-model]:     https://github.com/canonical/models/blob/main/xinyi-classic-22-amd64.json
[22-pi-arm64-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-22-pi-arm64.json
[20-pi-armhf-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-20-pi-armhf.json
[20-amd64-model]:     https://github.com/canonical/models/blob/main/ubuntu-core-20-amd64.json
[20-pi-arm64-model]:  https://github.com/canonical/models/blob/main/ubuntu-core-20-pi-arm64.json

[24-genio-arm64-model]: https://github.com/canonical/models/blob/main/devices/mediatek/genio/ubuntu-core-24-genio-arm64.json
[22-genio-arm64-model]: https://github.com/canonical/models/blob/main/devices/mediatek/genio/ubuntu-core-22-genio-arm64.json

[ubuntu-core-24-genio-arm64]: https://people.canonical.com/~platform/images/mediatek/ubuntu-core-24/genio-core-noble-emmc-20260526-44.tar.xz
[ubuntu-core-22-genio-arm64]: https://people.canonical.com/~platform/images/mediatek/ubuntu-core-22/genio-core-22-20250423-201.tar.xz

[22-tegra-jetson-model]: https://github.com/canonical/models/blob/main/devices/nvidia/jetson/ubuntu-core-22-tegra-jetson.model
[ubuntu-core-22-tegra-jetson]: https://cdimage.ubuntu.com/releases/jammy/release/nvidia-tegra/ubuntu-core-22-arm64+tegra-jetson.img.xz
