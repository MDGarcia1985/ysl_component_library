<!-- Generated from definition.yml; SHA-256: 35b7820ea4d67470e7afe74e2fcb9c586e6ad01c4a3f82eef6d6ebff94eeb855. Do not edit manually. -->
# NXP FRDM-IMX91

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | nxp/frdm-imx91 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | NXP |
| Legacy aliases | FRDM-IMX91, frdm_imx91 |
| Named pin records | 2 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** uart

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| family | documented | FRDM | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| dram | documented | value: 1; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| dram_type | documented | LPDDR4 | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| emmc | documented | value: 8; unit: GB; dimension: storage; rating kind: nominal | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| primary_core_clock | documented | value: 1400; unit: MHz; dimension: frequency; rating kind: nominal | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |

## Processors

### target

**Model:** i.MX 91

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| ethernet | ethernet | Not specified |  | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| usb | usb | Not specified |  | [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features) |
| console | uart | Not specified | RX: UART_RX; TX: UART_TX | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm.dts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UART_RX | Not specified | MX91_PAD_UART1_RXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm.dts) |
| UART_TX | Not specified | MX91_PAD_UART1_TXD |  | uart |  |  | [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm.dts) |

## Constraints and known issues

### coverage

**condition:** Partial mapping. Check board revision, header population, mux settings, jumper routes and electrical limits against the schematic and processor datasheet. Omitted contacts are unknown.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- product: [FRDM-IMX91 hardware features and design resources](https://www.nxp.com/design/design-center/development-boards-and-designs/FRDM-IMX91#features)
- manual: [UM12262 board manual (HTML)](https://www.nxp.com/webapp/Download?colCode=UM12262&isHTMLorPDF=HTML)
- datasheet: [IMX91IEC processor data sheet (HTML)](https://docs.nxp.com/bundle/IMX91IEC/page/topics/front_page.html)
- routing: [NXP Linux device tree console pin configuration](https://github.com/nxp-imx/linux-imx/blob/95410b04686fe850013838671606751bf66370a4/arch/arm64/boot/dts/freescale/imx91-11x11-frdm.dts)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
