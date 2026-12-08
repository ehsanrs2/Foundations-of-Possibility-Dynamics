# R16-Z / S6c.2 — PRISM owner-run result

**Run date:** 2026-12-08 (owner terminal transcript).
**Status reported by runner:** `PASS_SCOPED_PRISM_CONFORMANCE`.
**Evidence class:** developer-generated synthetic fixed-policy conformance only.

> Provenance note: this record is transcribed from the owner-provided terminal output. The local tar.gz creation command was shown, but the archive itself and its SHA-256 have not yet been uploaded for independent raw-export inspection. The report therefore records the run result, not an independent audit of the archive or PRISM distribution.

## Environment

- PRISM: `PRISM version 4.12`
- Java: `openjdk version "21.0.13.1" 2026-11-17`
- PRISM launcher SHA-256: `23d9aee8dd26cb277ba9fdeb2653811a0e70a07b46fa5f226cdbe818f87eab96`
- Horizon: 3 ticks; fault tick: 1
- Fixed policy: `repair iff delivered sensor report is absent; otherwise WAIT`
- External solver executed: `true`
- H1 confirmatory samples: 0; field labels: 0; sealed families accessed: `false`
- Properties checked: 9 per case × 9 cases = **81 exact PRISM queries**.

## Exact PRISM results

| Case | Pr(L) | Pr(L ∧ R) | Restored by F | Not restored | Not at risk | Censored | Unknown risk | q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `perfect_lag0_full` | 1/2 | 1/2 | 1/2 | 0 | 1/2 | 0 | 0 | 1 |
| `false_alarm_sensitivity_half` | 1/2 | 1/4 | 1/4 | 1/4 | 1/2 | 0 | 0 | 1/2 |
| `missed_loss_specificity_half` | 1/2 | 3/8 | 3/8 | 1/8 | 1/2 | 0 | 0 | 3/4 |
| `perfect_lag1_full` | 1/2 | 1/2 | 1/2 | 0 | 1/2 | 0 | 0 | 1 |
| `perfect_lag2_full` | 1/2 | 0 | 0 | 1/2 | 1/2 | 0 | 0 | 0 |
| `perfect_lag0_cutoff1` | 1/2 | 1/2 | 0 | 0 | 1/2 | 1/2 | 0 | — |
| `perfect_lag0_cutoff0` | 1/2 | 1/2 | 0 | 0 | 0 | 0 | 1 | — |
| `perfect_lag0_cutoff2` | 1/2 | 1/2 | 1/2 | 0 | 1/2 | 0 | 0 | — |
| `zero_loss_denominator` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | — |

All nine cases returned nine exact rational property values. The runner completed without a mismatch and ended with `PASS_SCOPED_PRISM_CONFORMANCE`. Per-case B6 status masses in the terminal report matched the PRISM status partition; the runner's exact-reference and B6 checks also completed.

## Per-case model/export hashes

| Case | Model SHA-256 | `.tra` SHA-256 | `.sta` SHA-256 | `.lab` SHA-256 |
|---|---|---|---|---|
| `perfect_lag0_full` | `20cd1cc569ee6b3a61b2e356f23b45de524fcb273a30d02da8493d409df04a4b` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `16f2e594c66292c240911d58ffc8cc4e7121c8e48c6f8915c5a94e7716b7b1bd` | `7f036b290b7f22ecfa950125823386eee5eac852d408a62be3f7ed9db520e65b` |
| `false_alarm_sensitivity_half` | `be5be90e0d62805ee39fa1a0bad6f7b2447e54b92debb56c2dfd2de668475688` | `adbe9b2d101a8554fcbf7c095f7d1db40cddac34135817edcdf166cb67904c41` | `0a7be9a2fc8f0dd6f90e2e86d8230d116d7fbe51884fc65dbff41c956bfd41f0` | `35b5033e285119bbc264ad2a4000da3a0400d65e6803101080141902460ab04c` |
| `missed_loss_specificity_half` | `5c63c3de5950157648cb3aac6147f67c62e2106073443f668bfcf4305b592227` | `ac3459e95e85c9d17f104cee8680f7cb359237bb98e150a2b94a8862333981d2` | `612625ee6cbbc94f5602720ba1adbfb0872f272cafaccd46f88aa982cc884ba2` | `273eba9b068ea9bfbae1e862d5200fcceeb2567d600bebc7f77c07354c20b082` |
| `perfect_lag1_full` | `57b2365f04a68bb459ed03ca6cbb3ebb7c48bafe7e49f764afd07e14fd65b69f` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `9482aa3c61416999fb3517b364f2ea0402b45927a01c71f081513ba23c90bb27` | `7f036b290b7f22ecfa950125823386eee5eac852d408a62be3f7ed9db520e65b` |
| `perfect_lag2_full` | `b40bacb4f700880e349f8425eef77516555eb37c5018b211ea0f0663fb19f1ed` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `d1d043b1e122c3c3cf51ccd350de9272ff937a20afe64fe8b3917ec91f896eb9` | `7f8524529e64b5fb5d30415aea134e2a82e83c3cf64b746008d4942bafd5743e` |
| `perfect_lag0_cutoff1` | `63c9be1ff7396ddbe4300a44e53031273fa7da4ae1fc998f94006fdba8a548c2` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `16f2e594c66292c240911d58ffc8cc4e7121c8e48c6f8915c5a94e7716b7b1bd` | `2f140e13648a30f876f4dbb73e1b71b053032108a53ced5cb101f32b7d80d141` |
| `perfect_lag0_cutoff0` | `4a982a37e1888129576b0c8761ea54ba88459329d0e93eb2f43526307493dbc7` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `16f2e594c66292c240911d58ffc8cc4e7121c8e48c6f8915c5a94e7716b7b1bd` | `53c10a3d96a7c9fd70f77a2bda49a037bbf2e20033ae0e0746b2abb0d35e4918` |
| `perfect_lag0_cutoff2` | `36f00a982ef6ef72b95d732eb3478aec0a02627bf489da9cb68f0036eb84fc96` | `a0b3f98ccd6c0d4fc536173d578be67b7070c755a86e61bd938e7ecd509b197a` | `16f2e594c66292c240911d58ffc8cc4e7121c8e48c6f8915c5a94e7716b7b1bd` | `7f036b290b7f22ecfa950125823386eee5eac852d408a62be3f7ed9db520e65b` |
| `zero_loss_denominator` | `de6934006255b27edd5245e5faab19d222d30eb6aa0406d7d60412de82159510` | `8788a507b961551a6f4f47ae9590fc313b5b9b07b740744fe1cecd7d0264163c` | `ed0d77c540bfda527f34ed84749ed10a94f8dc82726570c3700cad70141b2a52` | `e18f2dfbdaccb8c35d7a6c91f741aa128474c91e7beb7f66e582bc3be02d3249` |

- Shared properties SHA-256: `c9800410ff2e796e06673d1bb815ec5edeea978cebdbd489e7c45e5fdc685906`
- Each case also archived stdout/stderr hashes and byte counts in the local run directory.
- The runner command exported `.tra`, `.sta`, and `.lab` for each case.

## Interpretation and limits

A successful result supports a narrow claim: for these nine synthetic configurations and this one compiled fixed policy, PRISM 4.12's exact DTMC probabilities agree with the independent rational forward reference and the B6 exact distribution as encoded by the runner.

It does **not** validate the stipulated fault prior or sensor parameters against observations; establish empirical restoration probabilities; validate the general POMDP/MDP framework; compare or optimize policies; establish causal effects, predictive utility, theoretical novelty, or H1; or constitute independent peer review. The reference and PRISM model share the same frozen synthetic assumptions, so agreement is a translation/conformance check rather than independent validation of those assumptions.

## Reproduction and pending raw review

Owner-reported archive command:

```bash
tar -czf "$HOME/s6c2-prism-results.tar.gz" \
  -C /tmp s6c2-prism-results
```

Before closing the audit trail, upload `s6c2-prism-results.tar.gz` or provide its `ls -lh` and `sha256sum` output. Review the raw `.tra/.sta/.lab`, stdout/stderr, `expected.json`/`manifest.json` and `report.json`; verify the archive's SHA-256 and that its contents correspond to the hashes above.

**Disposition:** external PRISM execution reported PASS; owner-run report recorded; raw archive review pending. H1 remains paused and unregistered; zero confirmatory samples and zero field labels; sealed families untouched.
