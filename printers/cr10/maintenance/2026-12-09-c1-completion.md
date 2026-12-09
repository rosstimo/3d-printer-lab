# C1 completion, 2026-12-09

C1 accepted for basic machine readiness, not calibration or validated print quality.

- C1a: nine operator inspection checks PASS; preflight evidence reviewed in [C1a record](2026-12-09-c1a.md).
- C1b: eight independently evaluated post-flash checks PASS, 14 configuration hashes unchanged, matching host/MCU firmware and no warnings. See [installation record](2026-12-09-c1b-installation.md).
- C1c: operator explicitly reported PASS for emergency stop/recovery, hotend and bed heater response, X and Y endstops, BLTouch deploy/retract and sensor trigger, X and Y stepper motion, and both Z screws moving together. Console excerpt corroborates command issuance and released sensor states but does not independently demonstrate all physical results.
- C1c travel: operator explicitly reported PASS for normal homing, physical accessibility of configured X/Y maxima, absence of mechanical/cable interference, probe landing safely over bed, and clearance throughout remaining mesh area/travel paths. Retain existing offsets, travel limits and mesh bounds. Nozzle far corner X319/Y308 corresponds to probe X275/Y302, zero configured positive travel margin. Actual spare physical travel was not measured; do not extend limits based on this check.

Total 33 passed checks across the bounded C1 scope (9+8+10+6). The heater tests establish basic response, not PID tuning. Shared-Z motion does not establish alignment repeatability. Extruder/filament verification deferred to appropriate supervised hotend temperature. No full new mesh, configuration save or calibration claimed. Existing per-print full mesh retained. Gantry repair remains deferred. B1 tag unchanged.

Next: C2 thermal and build-surface calibration, preserve as-found and post-maintenance evidence; review existing PID, probe/Z-offset and tramming settings, tune one dependency at a time, record old/new settings and verify each deliberate save. No broad software upgrades. Use Mainsail for supervised actions; minimize SSH authentication and batch private evidence into one ZIP with visible stage messages. No repeat inventory.
