# Linux adapter selection on the SD boot

The ARM host selected the MCU address through unforced I2C_SLAVE on a read-only file description. The kernel accepted the selection. A separate open file description failed to obtain the cooperative lock while the first held it and succeeded after release. Both opens belonged to one process. This checks the lock mechanism without establishing exclusive control of every possible client.

The observer read all three adapter accounting records before opening the character device, before selection, after selection and after closing it. Each of the twelve records identified the same respective adapter instance as the earlier [SD observation](dwell.md). All counts remained zero and the busy flags were clear.

This is the expected result for the SD kernel. The i2c-dev selection handler checks for a conflicting bound client and stores the selected address in the file's private client. It does not send a request. Neither a successful selection nor zero counters establish an acknowledgment or a running MCU.

The test left a cooperative lock file in temporary RAM storage. No bus data call, reset, MCU download or fan adjustment was performed. The normal mining worker still needs its own supervised admission.
