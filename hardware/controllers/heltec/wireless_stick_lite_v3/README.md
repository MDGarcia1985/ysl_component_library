<!-- Generated from definition.yml; SHA-256: 49ca10783e6f754ab6ffbffbcf561db46c9829b0c80b2ae65d22a3eaefc58abb. Do not edit manually. -->
# Heltec Wireless Stick Lite V3

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | heltec/wireless-stick-lite-v3 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | Heltec Automation |
| Legacy aliases | heltec_wireless_stick_lite_v3 |
| Named pin records | 7 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** gpio, ground_reference, rf

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| radio_model | documented | SX1262 | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| usb_connector | documented | USB-C | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| battery_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 3; max: 4.2 | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| sleep_current | documented | dimension: current; unit: uA; rating kind: operating; max: 800; conditions: Manufacturer board sleep specification; configuration not established. | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| max_transmit_power | documented | 21 ± 1 dBm | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| oled_present | documented | no | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| radio_gpio_mapping | unknown | No independently verified mapping from schematic in this transcription; do not reuse WiFi LoRa 32 V3 mapping. | No source citation |

## Processors

### mcu

**Model:** ESP32-S3FN8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Onboard component inventory

| ID | Part | Role | Sources |
| --- | --- | --- | --- |
| radio | SX1262 | LoRa transceiver | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |
| usb_bridge | CP2102 | USB serial bridge | [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| usb_serial_uart | uart | Not specified | tx: GPIO43; rx: GPIO44 | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| rf | custom | Not specified | rf: RF | [HTIT-WSL V3 schematic](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3_Schematic_Diagram.pdf) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J2 | header | 20 | Not specified | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |

## Pin tables

### J2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPIO44 | 4 | GPIO44 |  | gpio |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| GPIO43 | 5 | GPIO43 |  | gpio |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| GPIO1 | 18 | GPIO1 |  | gpio |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| GPIO2 | 19 | GPIO2 |  | gpio |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| GPIO3 | 20 | GPIO3 |  | gpio |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |
| GND | 2 | GND |  | ground_reference |  |  | [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF | Not specified | RF |  | rf |  |  | [HTIT-WSL V3 schematic](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3_Schematic_Diagram.pdf) |

## Constraints and known issues

### antenna

**warning:** Attach an appropriate antenna before transmission.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [Wireless Stick Lite V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wireless-stick-lite/)
- pinout: [HTIT-WSL V3 Rev 1.1 datasheet pin map](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3%28Rev1.1%29.pdf)
- schematic: [HTIT-WSL V3 schematic](https://resource.heltec.cn/download/Wireless_Stick_Lite_V3/HTIT-WSL_V3_Schematic_Diagram.pdf)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
