# UART Protocol

This page covers the transport-level serial protocol observed between the host board and the mining side.

## Transport

**Confirmed**

- Device path on stock Linux: `/dev/ttyS1`
- Baud rate: **4,000,000**
- Framing: **8N1**
- No software or hardware flow control observed

## Frame format

```text
ff 55 FT CN <payload> CRC
|  |  |  |            |
|  |  |  chip number  CRC16-CCITT over FT through payload
|  |  frame type
|  header
header
```

## Known frame types

| Type | Direction | Purpose |
| ---: | --- | --- |
| `0x00` | host -> mining-side MCU | work frame |
| `0x01` | mining side -> host | work-response / short status |
| `0x02` | host -> mining-side MCU | algorithm select |
| `0x03` | mining side -> host | status / temperature code |
| `0x04` | mining side -> host | mining result |
| `0x05` | host -> mining-side MCU | ACK/NACK |

## Directionality summary

- The host sends work, algorithm-select, and ACK/NACK frames.
- The mining side sends work-response, status, and result frames.

## Evidence

- Passive UART captures and stock `cgminer` decompilation agree on the frame-type set above.

## Related pages

- [Frame types](frame-types.md)
- [ACK/NACK behavior](ack-nack-behavior.md)
- [Algorithm select](algorithm-select.md)

The MCU firmware processes these frames and accesses the ASIC through its register interface. A result frame is not itself a direct UART transmission by the ASIC silicon. One controlled Stage E capture contained a full 186-byte `0x04` frame whose nonce and 42 proof words independently verified against the submitted work. See the [ASIC execution path](../reverse-engineering/asic-architecture.md).

