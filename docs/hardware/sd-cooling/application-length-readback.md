# Three distinct G22 requests returned the same four bytes

On December 26, 2026 the cooling-only SD system completed one application code length request. The response replicated two earlier observations on the same boot across separate reader processes.

| Requested location | Intended interpretation | Response | Sequence time including checks |
|---|---|---|---:|
| 0x4f00020c | Loader data checksum slot | b33ec6c6 | 701.791 microseconds |
| 0x00003f30 | Original relay frame header | b33ec6c6 | 846.917 microseconds |
| 0x4f000210 | Application code word count | b33ec6c6 | 795.125 microseconds |

The known original and tuned application spans contain 8,068 words (0x1f84). Neither byte order of the last response matches. The count is normally written before transferring the payload, so even a match would not prove completed staging.

The final transfer used a 214.625 microsecond address selection and 158.625 microsecond read. Kernel issue totals advanced from 10 to 11 to 12 under the expected new owner. The other adapters stayed at zero. No recorded command or fault occurred. All four fan feedback channels advanced. Two 21-sample wall power windows before and after the exchange were flat at 14.7 W. Neither covered the transfer itself.

The host received bytes but cannot establish what is stored at those locations. The pattern is consistent with retained output or address aliasing. Equal contents remain possible. Treat the count as unavailable. Further arbitrary register reads cannot resolve this ambiguity without an independent known-value reference. No firmware load, payload write, reset or mining occurred in this experiment.
