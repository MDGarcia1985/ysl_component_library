<!-- Generated from definition.yml; SHA-256: 4f6b77e023198884c1cae9aedf50c3148113def4ad0eb4a84649673811462dd4. Do not edit manually. -->
# Arduino UNO Q

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | arduino/uno-q |
| Schema version | 1.0.0-draft.1 |
| Kind | board |
| Manufacturer | Arduino |
| Legacy aliases | arduino_uno_q |
| Named pin records | 172 |
| Interfaces | 25 |
| Verification | not_verified |

**Declared pin capabilities:** LPTIM1_CH1, LPTIM1_IN1, TIM1_CH1N, TIM1_CH2N, TIM1_CH3N, TIM1_CH4, TIM1_ETR, TIM2_CH1, TIM2_CH2, TIM2_CH3, TIM2_CH4, TIM3_CH1, TIM3_CH2, TIM3_CH3, TIM3_CH4, TIM4_CH1, TIM4_CH2, TIM4_CH3, TIM4_CH4, TIM8_CH4N, adc, analog_reference, audio, boot, can_rx, can_tx, clock, control, crs_sync, dac, dedicated_io, gpio, ground, i2c_scl, i2c_sda, mco, mipi_csi2, mipi_dsi, opamp1_vinm, opamp1_vinp, opamp1_vout, opamp_input, opamp_output, power, pssi, pwm, reference, reset, sdmmc1_cmd, spi_miso, spi_mosi, spi_sck, spi_ss, trace, uart_rx, uart_tx

**Family selectors:** variants ABX00162, ABX00173

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| form_factor | documented | UNO | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| length | documented | dimension: length; unit: mm; rating kind: nominal; value: 68.58 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| width | documented | dimension: length; unit: mm; rating kind: nominal; value: 53.34 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| ambient_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -10; max: 60; conditions: Ambient air near the board | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| dram_type | documented | LPDDR4X | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| storage_type | documented | eMMC | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| interprocessor_communication | documented | Arduino Bridge RPC, transport unspecified | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Processors

### mpu

**Model:** Qualcomm Dragonwing QRB2210

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| cores | documented | dimension: count; unit: count; rating kind: nominal; value: 4 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| clock | documented | dimension: frequency; unit: GHz; rating kind: nominal; value: 2 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| gpu | documented | Adreno 702 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| gpu_clock | documented | dimension: frequency; unit: MHz; rating kind: nominal; value: 845 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| isp | documented | Dual ISP, 13 + 13 MP or 25 MP at 30 fps | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### mcu

**Model:** STMicroelectronics STM32U585

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| clock | documented | dimension: frequency; unit: MHz; rating kind: maximum; value: 160 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| flash | documented | dimension: storage; unit: MB; rating kind: nominal; value: 2 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| sram | documented | dimension: storage; unit: kB; rating kind: nominal; value: 786 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Variants

### ABX00162

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| ram | documented | dimension: storage; unit: GB; rating kind: nominal; value: 2 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| emmc | documented | dimension: storage; unit: GB; rating kind: nominal; value: 16 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### ABX00173

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| ram | documented | dimension: storage; unit: GB; rating kind: nominal; value: 4 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| emmc | documented | dimension: storage; unit: GB; rating kind: nominal; value: 32 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Onboard component inventory

| ID | Part | Role | Sources |
| --- | --- | --- | --- |
| PMIC1 | Qualcomm PM4125 | power management and audio | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| U2901 | WCBN3536A | radio | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| U3001 | ANX7625 | DSI to DisplayPort bridge | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### U2901

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| chipset | documented | WCN3980 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| wifi | documented | Dual-band 802.11a/b/g/n/ac over SDIO | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| bluetooth | documented | 5.1 over UART | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| antenna | documented | Shared PCB antenna | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Resource conflicts

| ID | Pins | Participants | Policy | Condition | Source rule | Sources |
| --- | --- | --- | --- | --- | --- | --- |
| spi2 |  | interface:SPI2_header, interface:SPI2_digital | at_most_one_active |  | Only one header can use SPI2 at a time. | [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| display |  | interface:displayport, interface:DSI0 | at_most_one_active |  | The DSI source is multiplexed between USB-C and JMEDIA. | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf); [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

## Power and electrical summary

### VBUS

**Role:** input; **Limit scope:** Not independently classified

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 4.5; typical: 5; max: 5.5 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| input_current | documented | dimension: current; unit: A; rating kind: maximum; value: 3; conditions: Board supply input, no peripheral output allowance implied | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### DC_IN

**Role:** input; **Limit scope:** Not independently classified

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 7; max: 24 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### 5V_SYS

**Role:** rail; **Limit scope:** Not independently classified

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| input_current | documented | dimension: current; unit: A; rating kind: maximum; value: 3; conditions: Board supply input, no peripheral output allowance implied | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### PWR_3P8V

**Role:** rail; **Limit scope:** Not independently classified

**Possible input dependencies:** 5V_SYS

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.8 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### PWR_3P3V

**Role:** rail; **Limit scope:** Not independently classified

**Possible input dependencies:** PWR_3P8V

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 3.1; typical: 3.3; max: 3.5 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### VREG_L15A_1P8V

**Role:** rail; **Limit scope:** Not independently classified

**Possible input dependencies:** 5V_SYS

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### VCOIN

**Role:** backup; **Limit scope:** Not independently classified

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| USART1 | uart | mcu | rx: D0; tx: D1 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| FDCAN1 | can_controller | mcu | tx: D4; rx: D5 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| I2C2 | i2c | mcu | sda: D20; scl: D21 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| I2C3 | i2c | mcu | sda: A4; scl: A5 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| I2C4_QWIIC | i2c | mcu | sda: QWIIC_SDA; scl: QWIIC_SCL | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| I2C4_JMISC | i2c | mcu | sda: MCU_I2C4_SDA; scl: MCU_I2C4_SCL | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SPI2_digital | spi | mcu | ss: D10; mosi: D11; miso: D12; sck: D13 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| SPI2_header | spi | mcu | mosi: JSPI_MOSI; miso: JSPI_MISO; sck: JSPI_SCK | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| PWM | pwm | mcu | TIM1: D5, D11; TIM3: D3, D6; TIM4: D9, D10 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| ADC | adc | mcu | inputs: A0, A1, A2, A3, A4, A5 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| DAC | dac | mcu | DAC0: A0; DAC1: A1 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| OPAMP2 | opamp | mcu | positive: A2; negative: A3; output: D3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| OPAMP1 | opamp | mcu | positive: MCU_OPAMP1_VINP; negative: MCU_OPAMP1_VINM; output: MCU_OPAMP1_VOUT | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SE4 | uart | mpu | tx: SOC_SE4_TX; rx: SOC_SE4_RX | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| PSSI | pssi | mcu | D0: MCU_PSSI_D0; D1: MCU_PSSI_D1; D2: MCU_PSSI_D2; D3: MCU_PSSI_D3; D4: MCU_PSSI_D4; D5: MCU_PSSI_D5; D6: MCU_PSSI_D6; D7: MCU_PSSI_D7; PDCK: MCU_PSSI_PDCK; RDY: MCU_PSSI_RDY; DE: MCU_PSSI_DE | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| TRACE | trace | mcu | CLK: MCU_TRACE_CLK; D0: MCU_TRACE_D0; D2: MCU_TRACE_D2; D3: MCU_TRACE_D3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| audio | audio | mpu | EAR P R: EAR_P_R; MIC2 INP: MIC2_INP; EAR M R: EAR_M_R; MIC2 INM: MIC2_INM; LINEOUT P: LINEOUT_P; MIC2 BIAS: MIC2_BIAS; LINEOUT M: LINEOUT_M; HPH L: HPH_L; HPH R: HPH_R; HPH REF: HPH_REF; HS DET: HS_DET | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| DSI0 | mipi_dsi | mpu | CLK M: MIPI_DSI0_CLK_M; L1 P: MIPI_DSI0_L1_P; CLK P: MIPI_DSI0_CLK_P; L1 M: MIPI_DSI0_L1_M; L2 M: MIPI_DSI0_L2_M; L0 P: MIPI_DSI0_L0_P; L2 P: MIPI_DSI0_L2_P; L0 M: MIPI_DSI0_L0_M; L3 M: MIPI_DSI0_L3_M; L3 P: MIPI_DSI0_L3_P | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0 | mipi_csi2 | mpu | C0 LN0 M: CSI0_C0_LN0_M; B0 LN0 P: CSI0_B0_LN0_P; B1 LN1 M: CSI0_B1_LN1_M; A1 LN1 P: CSI0_A1_LN1_P; A0 CLK M: CSI0_A0_CLK_M; NC CLK P: CSI0_NC_CLK_P; A2 LN2 M: CSI0_A2_LN2_M; C1 LN2 P: CSI0_C1_LN2_P; C2 LN3 M: CSI0_C2_LN3_M; B2 LN3 P: CSI0_B2_LN3_P | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1 | mipi_csi2 | mpu | B2 LN3 P: CSI1_B2_LN3_P; C2 LN3 M: CSI1_C2_LN3_M; C1 LN2 P: CSI1_C1_LN2_P; A2 LN2 M: CSI1_A2_LN2_M; NC CLK P: CSI1_NC_CLK_P; A0 CLK M: CSI1_A0_CLK_M; A1 LN1 P: CSI1_A1_LN1_P; B1 LN1 M: CSI1_B1_LN1_M; B0 LN0 P: CSI1_B0_LN0_P; C0 LN0 M: CSI1_C0_LN0_M | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CCI0 | i2c | mpu | sda: CCI_I2C_SDA0; scl: CCI_I2C_SCL0 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CCI1 | i2c | mpu | sda: CCI_I2C_SDA1; scl: CCI_I2C_SCL1 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| camera_clocks | clock | mpu | mclk: SOC_CAM_MCLK0, SOC_CAM_MCLK1 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| usb | usb | mpu |  | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| displayport | custom | mpu |  | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### ADC

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| resolution | documented | dimension: resolution; unit: bit; rating kind: resolution; values: 8, 10, 12, 14 | [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |

### DAC

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| resolution | documented | dimension: resolution; unit: bit; rating kind: resolution; values: 8, 10, 12 | [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| JDIGITAL | UNO_digital | 18 | Not specified | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| JANALOG | UNO_analog_and_power | 14 | Not specified | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| JSPI | 2x3_SPI | 6 | Not specified | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| QWIIC | Qwiic | 4 | Not specified | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| JCTL | control_and_console | 10 | Not specified | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| JMISC | mixed_expansion | 60 | Not specified | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| JMEDIA | media_expansion | 60 | Not specified | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JUSB1 | USB-C | Not specified | mpu | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Pin tables

### JANALOG

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BOOT | 1 | MCU_BOOT0 |  | boot |  |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| IOREF | 2 | PWR_3P3V |  | reference |  | 3V3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| RESET | 3 | MCU_NRST |  | reset |  |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf) |
| 3V3 | 4 | PWR_3P3V |  | power | +3V3 |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| 5V | 5 | 5V_SYS |  | power | +5V |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JANALOG_6 | 6 | GND |  | ground |  | GND | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JANALOG_7 | 7 | GND |  | ground |  | GND | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| VIN | 8 | DC_IN |  | power |  |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| A0 | 9 | PA4 |  | gpio, adc, TIM2_CH1, dac | D14, DAC0 |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| A1 | 10 | PA5 |  | gpio, adc, TIM3_CH1, dac | D15, DAC1 |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| A2 | 11 | PA6 |  | gpio, adc, TIM3_CH2, opamp_input | D16, OPAMP2_INPUT+ |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| A3 | 12 | PA7 |  | gpio, adc, opamp_input | D17, OPAMP2_INPUT- |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| A4 | 13 | PC1 |  | gpio, adc, LPTIM1_CH1, i2c_sda | D18, I2C3_SDA, SDA2 |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| A5 | 14 | PC0 |  | gpio, adc, LPTIM1_IN1, i2c_scl | D19, I2C3_SCL, SCL2 |  | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |

#### BOOT

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### RESET

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| five_volt_tolerant | documented | no | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| absolute_input_limit | documented | dimension: voltage; unit: V; rating kind: absolute_maximum; value: 3.6; conditions: Approximate at VDD = 3.3 V. Limit is VDD + 0.3 V. | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| five_volt_tolerant | documented | no | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |
| absolute_input_limit | documented | dimension: voltage; unit: V; rating kind: absolute_maximum; value: 3.6; conditions: Approximate at VDD = 3.3 V. Limit is VDD + 0.3 V. | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

#### A5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

### JCTL

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| JCTL_1 | 1 | GND |  | ground |  | GND | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| USB_BOOT | 2 | USB_BOOT |  | control |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| VOL_DOWN | 3 | GPIO_36 |  | gpio |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| SOC_SE4_TX | 4 | SOC_SE4_TX |  | uart_tx |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| VOL_UP | 5 | GPIO_96 |  | gpio |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| SOC_SE4_RX | 6 | SOC_SE4_RX |  | uart_rx |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| JCTL_7 | 7 | GND |  | ground |  | GND | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| PMIC_RESET | 8 | PMIC_RESET |  | reset |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |
| JCTL_9 | 9 | VREG_L15A_1P8V |  | power |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| VBUS_DISABLE | 10 | VBUS_DISABLE |  | control |  |  | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### USB_BOOT

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### VOL_DOWN

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### SOC_SE4_TX

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### VOL_UP

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### SOC_SE4_RX

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### PMIC_RESET

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### VBUS_DISABLE

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

### JDIGITAL

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0 | 1 | PB7 |  | gpio, TIM4_CH2, uart_rx | USART1_RX, RX |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D1 | 2 | PB6 |  | gpio, TIM4_CH1, uart_tx | USART1_TX, TX |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D2 | 3 | PB3 |  | gpio, TIM2_CH2 |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D3 | 4 | PB0 |  | gpio, TIM3_CH3, pwm, opamp_output | OPAMP2_OUTPUT |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D4 | 5 | PA12 |  | gpio, TIM1_ETR, can_tx | FDCAN1_TX |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D5 | 6 | PA11 |  | gpio, TIM1_CH4, pwm, can_rx | FDCAN1_RX |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D6 | 7 | PB1 |  | gpio, TIM3_CH4, pwm |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D7 | 8 | PB2 |  | gpio, TIM8_CH4N |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D8 | 9 | PB4 |  | gpio, TIM3_CH1 |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D9 | 10 | PB8 |  | gpio, TIM4_CH3, pwm |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D10 | 11 | PB9 |  | gpio, TIM4_CH4, pwm, spi_ss | SPI2_SS, SS |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D11 | 12 | PB15 |  | gpio, TIM1_CH3N, pwm, spi_mosi | SPI2_MOSI, MOSI, COPI |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D12 | 13 | PB14 |  | gpio, TIM1_CH2N, spi_miso | SPI2_MISO, MISO, CIPO |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D13 | 14 | PB13 |  | gpio, TIM1_CH1N, spi_sck | SPI2_SCK, SCK |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D20 | 17 | PB11 |  | gpio, TIM2_CH4, i2c_sda | I2C2_SDA, SDA |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| D21 | 18 | PB10 |  | gpio, TIM2_CH3, i2c_scl | I2C2_SCL, SCL |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf); [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/) |
| GND | 15 | GND |  | ground |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| AREF | 16 | AREF |  | analog_reference |  |  | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| five_volt_tolerant | documented | no | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |
| input_ceiling | documented | dimension: voltage; unit: V; rating kind: maximum; value: 3.6; conditions: TT pad tolerance, not a logic supply rating. | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D11

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D12

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D13

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D20

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

#### D21

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28) |

### JMEDIA

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| JMEDIA_1 | 1 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_2 | 2 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| MIPI_DSI0_CLK_M | 3 | MIPI_DSI0_CLK_M |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L1_P | 4 | MIPI_DSI0_L1_P |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_CLK_P | 5 | MIPI_DSI0_CLK_P |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L1_M | 6 | MIPI_DSI0_L1_M |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_7 | 7 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_8 | 8 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| MIPI_DSI0_L2_M | 9 | MIPI_DSI0_L2_M |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L0_P | 10 | MIPI_DSI0_L0_P |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L2_P | 11 | MIPI_DSI0_L2_P |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L0_M | 12 | MIPI_DSI0_L0_M |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_13 | 13 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_14 | 14 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| MIPI_DSI0_L3_M | 15 | MIPI_DSI0_L3_M |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| SOC_CAM_MCLK0 | 16 | GPIO_20 |  | clock |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| MIPI_DSI0_L3_P | 17 | MIPI_DSI0_L3_P |  | mipi_dsi |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| SOC_CAM_MCLK1 | 18 | GPIO_21 |  | clock |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_19 | 19 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_20 | 20 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CSI0_C0_LN0_M | 21 | CSI0_C0_LN0_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CCI_I2C_SDA1 | 22 | GPIO_29 |  | i2c_sda |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0_B0_LN0_P | 23 | CSI0_B0_LN0_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CCI_I2C_SCL1 | 24 | GPIO_30 |  | i2c_scl |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_25 | 25 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_26 | 26 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CSI0_B1_LN1_M | 27 | CSI0_B1_LN1_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_B2_LN3_P | 28 | CSI1_B2_LN3_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0_A1_LN1_P | 29 | CSI0_A1_LN1_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_C2_LN3_M | 30 | CSI1_C2_LN3_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_31 | 31 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_32 | 32 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CSI0_A0_CLK_M | 33 | CSI0_A0_CLK_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_C1_LN2_P | 34 | CSI1_C1_LN2_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0_NC_CLK_P | 35 | CSI0_NC_CLK_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_A2_LN2_M | 36 | CSI1_A2_LN2_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_37 | 37 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_38 | 38 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CSI0_A2_LN2_M | 39 | CSI0_A2_LN2_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_NC_CLK_P | 40 | CSI1_NC_CLK_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0_C1_LN2_P | 41 | CSI0_C1_LN2_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_A0_CLK_M | 42 | CSI1_A0_CLK_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_43 | 43 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_44 | 44 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CSI0_C2_LN3_M | 45 | CSI0_C2_LN3_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_A1_LN1_P | 46 | CSI1_A1_LN1_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI0_B2_LN3_P | 47 | CSI0_B2_LN3_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_B1_LN1_M | 48 | CSI1_B1_LN1_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_49 | 49 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_50 | 50 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| CCI_I2C_SCL0 | 51 | GPIO_23 |  | i2c_scl |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_B0_LN0_P | 52 | CSI1_B0_LN0_P |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CCI_I2C_SDA0 | 53 | GPIO_22 |  | i2c_sda |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| CSI1_C0_LN0_M | 54 | CSI1_C0_LN0_M |  | mipi_csi2 |  |  | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |
| JMEDIA_55 | 55 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_56 | 56 | GND |  | ground |  | GND | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_57 | 57 | DC_IN |  | power |  | VIN | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_58 | 58 | PWR_3P3V |  | power |  | 3V3 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_59 | 59 | DC_IN |  | power |  | VIN | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMEDIA_60 | 60 | PWR_3P3V |  | power |  | 3V3 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

#### SOC_CAM_MCLK0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

#### SOC_CAM_MCLK1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

#### CCI_I2C_SDA1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

#### CCI_I2C_SCL1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

#### CCI_I2C_SCL0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

#### CCI_I2C_SDA0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25) |

### JMISC

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MCU_PSSI_D0 | 1 | PC6 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_SDMMC1_CMD | 2 | PD2 |  | sdmmc1_cmd |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D1 | 3 | PC7 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_TRACE_CLK | 4 | PE2 |  | trace |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D2 | 5 | PC8 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_TRACE_D0 | 6 | PE3 |  | trace |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D3 | 7 | PC9 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_TRACE_D2 | 8 | PE5 |  | trace |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D4 | 9 | PE4 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_TRACE_D3 | 10 | PE6 |  | trace |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D5 | 11 | PI4 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PE7 | 12 | PE7 |  | gpio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D6 | 13 | PI6 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PE8 | 14 | PE8 |  | gpio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_D7 | 15 | PI7 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_I2C4_SCL | 16 | PF14 |  | i2c_scl |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf) |
| MCU_PSSI_PDCK | 17 | PD9 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_I2C4_SDA | 18 | PF15 |  | i2c_sda |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf) |
| MCU_PSSI_RDY | 19 | PI5 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_OPAMP1_VOUT | 20 | PA3 |  | opamp1_vout |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_PSSI_DE | 21 | PD8 |  | pssi |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_OPAMP1_VINP | 22 | PA0 |  | opamp1_vinp |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_MCO | 23 | PA8 |  | mco |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_OPAMP1_VINM | 24 | PA1 |  | opamp1_vinm |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| MCU_CRS_SYNC | 25 | PA10 |  | crs_sync |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| JMISC_26 | 26 | GND |  | ground |  | GND | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_27 | 27 | GND |  | ground |  | GND | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| EAR_P_R | 28 | EAR_P_R |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| MIC2_INP | 29 | MIC2_INP |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| EAR_M_R | 30 | EAR_M_R |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| MIC2_INM | 31 | MIC2_INM |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| LINEOUT_P | 32 | LINEOUT_P |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| MIC2_BIAS | 33 | MIC2_BIAS |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| LINEOUT_M | 34 | LINEOUT_M |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| JMISC_35 | 35 | GND |  | ground |  | GND | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| HPH_L | 36 | HPH_L |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| SOC_GPIO_0_SE0 | 37 | SOC_GPIO_0_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| HPH_R | 38 | HPH_R |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| SOC_GPIO_1_SE0 | 39 | SOC_GPIO_1_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| HPH_REF | 40 | HPH_REF |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| SOC_GPIO_2_SE0 | 41 | SOC_GPIO_2_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| HS_DET | 42 | HS_DET |  | audio |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| SOC_GPIO_3_SE0 | 43 | SOC_GPIO_3_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| JMISC_44 | 44 | GND |  | ground |  | GND | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| SOC_GPIO_86_SE0 | 45 | SOC_GPIO_86_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_98 | 46 | SOC_GPIO_98 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_82_SE0 | 47 | SOC_GPIO_82_SE0 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_99 | 48 | SOC_GPIO_99 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_18 | 49 | SOC_GPIO_18 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_100 | 50 | SOC_GPIO_100 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_28 | 51 | SOC_GPIO_28 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| SOC_GPIO_101 | 52 | SOC_GPIO_101 |  | dedicated_io |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |
| JMISC_53 | 53 | PWR_3P3V |  | power |  | 3V3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_54 | 54 | 5V_SYS |  | power |  | 5V | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_55 | 55 | PWR_3P3V |  | power |  | 3V3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_56 | 56 | 5V_SYS |  | power |  | 5V | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_57 | 57 | +1V8 |  | power |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_58 | 58 | GND |  | ground |  | GND | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_59 | 59 | VCOIN |  | power |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JMISC_60 | 60 | VBAT |  | power |  |  | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

#### MCU_PSSI_D0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_SDMMC1_CMD

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_TRACE_CLK

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_TRACE_D0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_TRACE_D2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_TRACE_D3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PE7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PE8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_D7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_I2C4_SCL

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_PDCK

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_I2C4_SDA

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_RDY

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_PSSI_DE

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_MCO

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### MCU_CRS_SYNC

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_0_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_1_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_2_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_3_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_86_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_98

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_82_SE0

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_99

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_18

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_100

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_28

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### SOC_GPIO_101

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 1.8 | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

#### JMISC_57

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| designation | documented | +1V8 (IN) | [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

### JSPI

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| JSPI_MISO | 1 | PC2 |  | spi_miso |  |  | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| JSPI_SCK | 3 | PD1 |  | spi_sck |  |  | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| JSPI_MOSI | 4 | PC3 |  | spi_mosi |  |  | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf); [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf) |
| JSPI_2 | 2 | 5V_SYS |  | power |  | 5V | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| JSPI_RESET | 5 | MCU_NRST |  | reset |  | RESET | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf) |
| JSPI_6 | 6 | GND |  | ground |  | GND | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

#### JSPI_MISO

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### JSPI_SCK

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### JSPI_MOSI

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### JSPI_RESET

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

### QWIIC

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QWIIC_1 | 1 | GND |  | ground |  | GND | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| QWIIC_2 | 2 | PWR_3P3V |  | power |  | 3V3 | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| QWIIC_SDA | 3 | PD13 |  | i2c_sda | I2C4_SDA |  | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |
| QWIIC_SCL | 4 | PD12 |  | i2c_scl | I2C4_SCL |  | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27); [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf); [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c) |

#### QWIIC_SDA

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

#### QWIIC_SCL

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27) |

## Constraints and known issues

### dram

**source_conflict:** Manual and pinout say LPDDR4. Use LPDDR4X per datasheet §2.2.1.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### pmic

**source_conflict:** Manual overview names PM4145. Use PM4125 per datasheet §§3.3 and 4.3, also shown on pinout p. 1.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### input_tolerance

**source_conflict:** Pinout p. 1 excludes only A0 and A1 from 5 V tolerance. Datasheet §§9.6–9.7 also exclude D3 (PB0, 3.6 V ceiling). Never apply 5 V to any of these three. Other FT input tolerance does not imply 5 V outputs.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### jmisc_1v8

**source_conflict:** Datasheet §2.2.3 says OUT while §9.1 says IN for JMISC 57. Retain the table designation in notes and leave usable direction unspecified. Verify the board revision before driving or loading this rail.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| direction | conflicting | Conflicting claims: input; output | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf); [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22) |

### system_supply

**source_conflict:** Output labels in §2.2.3 and the header tables omit the input function. Section 3.1 and detailed pin notes permit regulated 5 V input on all three headers. The 3 A input limit is not an output rating.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### adc_range

**limit:** Keep A0 and A1 between ground and VREF+ (approximately 3.3 V). VDD + 0.3 V is an absolute maximum, outside normal operation.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| input_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 0; max: 3.3; conditions: At nominal VREF+ of 3.3 V. Actual upper bound is VREF+. | [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29) |

### levels

**warning:** Use level translation between incompatible 1.8 V and 3.3 V logic. Keep analog audio and MIPI pairs separate from GPIO. JCTL logic is 1.8 V only.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### i2c4

**condition:** PD12/PD13 and PF14/PF15 are distinct pad routes for one I2C4 peripheral. Do not count them as independent controllers.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### mux

**condition:** Select compatible alternate functions per pad. In particular, D5 is shared by CAN RX and PWM. A4/A5 are separate from D20/D21.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Onboard and wireless features

### matrix

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| rows | documented | dimension: count; unit: count; rating kind: nominal; value: 8 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| columns | documented | dimension: count; unit: count; rating kind: nominal; value: 13 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### power_led

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### JBTN1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| reboot_hold | documented | dimension: time; unit: s; rating kind: minimum; value: 5 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### LED1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| red | documented | GPIO_41 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| green | documented | GPIO_42 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| blue | documented | GPIO_60 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| active_low | documented | yes | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### LED2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| red | documented | GPIO_39 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| green | documented | GPIO_40 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| blue | documented | GPIO_47 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| active_low | documented | yes | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### LED3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| red | documented | PH10 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| green | documented | PH11 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| blue | documented | PH12 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| active_low | documented | yes | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

### LED4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| red | documented | PH13 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| green | documented | PH14 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| blue | documented | PH15 | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |
| active_low | documented | yes | [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf) |

## Sources

- ds: [Arduino UNO Q datasheet](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf)
- manual: [Arduino UNO Q User Manual](https://docs.arduino.cc/tutorials/uno-q/user-manual/)
- pinout: [UNO Q Full Pinout](https://docs.arduino.cc/resources/pinouts/ABX00162-full-pinout.pdf)
- schematic: [ABX00162 schematic](https://docs.arduino.cc/resources/schematics/ABX00162-schematics.pdf)
- examples: [Arduino UNO Q manual examples](https://docs.arduino.cc/tutorials/uno-q/user-manual/#i2c)
- jmisc: [UNO Q §9.1 JMISC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=22)
- jmedia: [UNO Q §9.2 JMEDIA](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=25)
- qwiic: [UNO Q §9.3 QWIIC](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27)
- jspi: [UNO Q §9.4 JSPI](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27)
- jctl: [UNO Q §9.5 JCTL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=27)
- jdigital: [UNO Q §9.6 JDIGITAL](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=28)
- janalog: [UNO Q §9.7 JANALOG](https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf#page=29)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
