<!-- Generated from definition.yml; SHA-256: 419d8bf552e78d49e7debb9f9564c4a457ac5d073198a0703782497404ab9385. Do not edit manually. -->
# Heltec WiFi LoRa 32 V3

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | heltec/wifi-lora-32-v3 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | Heltec Automation |
| Legacy aliases | heltec_wifi_lora_32_v3 |
| Named pin records | 17 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** gpio, internal_oled_reset, internal_oled_scl, internal_oled_sda, internal_radio_busy, internal_radio_cs, internal_radio_dio1, internal_radio_miso, internal_radio_mosi, internal_radio_reset, internal_radio_sck, rf

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| radio_model | documented | SX1262 | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| wireless | documented | 2.4 GHz Wi-Fi and Bluetooth LE plus sub-GHz LoRa | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| oled_present | documented | yes | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| usb_connector | documented | USB-C | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| battery_nominal_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.7 | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| radio_max_tx_power | documented | 21 ± 1 dBm; board-level specification | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3 | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |

## Processors

### mcu

**Model:** ESP32-S3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Onboard component inventory

| ID | Part | Role | Sources |
| --- | --- | --- | --- |
| radio | SX1262 | LoRa transceiver | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| radio_spi | spi | Not specified | sck: GPIO9; mosi: GPIO10; miso: GPIO11; cs: GPIO8 | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| radio_control | gpio | Not specified | reset: GPIO12; busy: GPIO13; dio1: GPIO14 | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| oled | i2c | Not specified | sda: GPIO17; scl: GPIO18 | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| rf | custom | Not specified | rf: RF | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPIO9 | Not specified | GPIO9 |  | internal_radio_sck |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO10 | Not specified | GPIO10 |  | internal_radio_mosi |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO11 | Not specified | GPIO11 |  | internal_radio_miso |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO8 | Not specified | GPIO8 |  | internal_radio_cs |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO12 | Not specified | GPIO12 |  | internal_radio_reset |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO13 | Not specified | GPIO13 |  | internal_radio_busy |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO14 | Not specified | GPIO14 |  | internal_radio_dio1 |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO1 | Not specified | GPIO1 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO2 | Not specified | GPIO2 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO4 | Not specified | GPIO4 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO5 | Not specified | GPIO5 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO6 | Not specified | GPIO6 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO7 | Not specified | GPIO7 |  | gpio |  |  | [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance) |
| GPIO17 | Not specified | GPIO17 |  | internal_oled_sda |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO18 | Not specified | GPIO18 |  | internal_oled_scl |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| GPIO21 | Not specified | GPIO21 |  | internal_oled_reset |  |  | [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf) |
| RF | Not specified | RF |  | rf |  |  | [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) |

## Constraints and known issues

### antenna

**warning:** Attach the correct frequency-band antenna before RF transmission.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### radio_pins

**warning:** Onboard radio signals are reserved; do not treat them as unconstrained external GPIO.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### reserved

**warning:** GPIO33–38 and 26 are associated with flash/SubSPI; GPIO43/44 with USB serial; GPIO21 with OLED reset.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [WiFi LoRa 32 V3 hardware overview](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/)
- pinout: [WiFi LoRa 32 V3 GPIO guide](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/Pin-diagram-guidance)
- schematic: [WiFi LoRa 32 V3.2 schematic](https://resource.heltec.cn/download/WiFi_LoRa_32_V3/schematic/WiFi_LoRa_32_V3.2_Schematic_Diagram.pdf)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
