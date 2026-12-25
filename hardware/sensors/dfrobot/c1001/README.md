<!-- Generated from definition.yml; SHA-256: 8eb4543ea5f88c636ceb3c9c12cb941e7fd0a21c94dda0dbd6d951a5072fdaf3. Do not edit manually. -->
# DFRobot C1001 60 GHz mmWave human detection radar

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/c1001 |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_c1001, SEN0623, C1001 |
| Named pin records | 6 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** digital_output, ground_reference, power_input, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 5 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| working_current | documented | dimension: current; unit: mA; rating kind: operating; max: 100 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; min: 61; max: 61.5 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| transmit_power | derived | dimension: power; unit: mW; rating kind: unspecified; value: 3.981072 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| general_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 11 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/); [SEN0623 product specifications](https://www.dfrobot.com/product-2861.html) |
| fall_mode_horizontal_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 100 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| fall_mode_vertical_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 100 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| sleep_detection_range | documented | dimension: length; unit: m; rating kind: operating; min: 0.4; max: 2.5; conditions: Chest measurement in sleep mode | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| vital_sign_range | documented | dimension: length; unit: m; rating kind: operating; min: 0.4; max: 1.5; conditions: Chest measurement for respiration and heartbeat | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| respiration_frequency_hz | derived | dimension: frequency; unit: Hz; rating kind: operating; min: 0.1666666667; max: 0.4166666667; conditions: Vendor respiration measurement range; endpoints rounded. | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| respiration_measurement_range | documented | 10–25 breaths/min; vendor measurement range, not a normal reference interval. | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| heartbeat_frequency_hz | derived | dimension: frequency; unit: Hz; rating kind: operating; min: 1; max: 1.6666666667; conditions: Vendor heartbeat measurement range; upper endpoint rounded. | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| heartbeat_measurement_range | documented | 60–100 beats/min; vendor measurement range, not a normal reference interval. | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -20; max: 60 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| raw_radar_iq | unknown | No raw I/Q stream documented by the reviewed sources. | No source citation |
| uart_logic_thresholds | unknown | UART input/output threshold specifications not established by reviewed documents. | No source citation |
| medical_validation | unknown | Clinical validation and approval are not established by the reviewed documents. | No source citation |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: RX; tx: TX | [C1001 UART and sleep information](https://wiki.dfrobot.com/sen0623/docs/21572) |
| power | power | Not specified | supply: VIN; ground: GND | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| status | gpio | Not specified | io2: IO2; io1: IO1 | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 115200 | [C1001 UART and sleep information](https://wiki.dfrobot.com/sen0623/docs/21572); [SEN0623 UART example](https://wiki.dfrobot.com/sen0623/docs/21573) |
| framing | documented | 8N1 | [C1001 UART and sleep information](https://wiki.dfrobot.com/sen0623/docs/21572) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | module_header | 6 | Not specified | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | Not specified | VIN |  | power_input |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| GND | Not specified | GND |  | ground_reference |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| RX | Not specified | RX |  | uart_rx |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| TX | Not specified | TX |  | uart_tx |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| IO2 | Not specified | IO2 |  | digital_output |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |
| IO1 | Not specified | IO1 |  | digital_output |  |  | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |

#### IO2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| output_logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3; conditions: Fall mode active | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |

#### IO1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| output_logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3; conditions: Fall mode active | [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/) |

## Constraints and known issues

### mode_specific_range

**warning:** Do not equate maximum general presence detection distance with chest respiration or heartbeat measurement distance.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### clinical_use

**warning:** Experimental sensing only; do not rely on this definition or sensor as a medical or emergency alarm.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [C1001 SEN0623 specifications and pinout](https://wiki.dfrobot.com/sen0623/)
- protocol: [C1001 UART and sleep information](https://wiki.dfrobot.com/sen0623/docs/21572)
- modes: [C1001 detection modes](https://wiki.dfrobot.com/sen0623/docs/21502)
- product: [SEN0623 product specifications](https://www.dfrobot.com/product-2861.html)
- example: [SEN0623 UART example](https://wiki.dfrobot.com/sen0623/docs/21573)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
