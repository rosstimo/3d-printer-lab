# C3 final Y velocity review (2026-12-11)

Private ZIP cr10-c3-y-velocity-cw5MCn.zip SHA-256 e83c1a2ca5ab1659fc7c4c6ee04b1fb047efbb42f652b058ec6f4fdea8cfcc82. CRC, exact unique membership and both manifest payload sizes and hashes independently verified. Clean FW feature commit 6441f8b8ab6d30824d07cf6d3f9f81f5325e4aea. Script and motion log retained; no console history or external motion instrumentation in this package.

Cold, homed printer X150/Y50/Z20, original runtime 100/500/SCV5/minimum cruise ratio 0.5. Five reference counts [-10753,-10753,-10760,-10762,-10761], range 9 microsteps (0.1125 mm at 80 microsteps/mm). Final baseline used as reference. Each stage five round trips Y50–250, original limits restored before single-axis homing and GET_POSITION. All five operator decisions accepted.

| Velocity mm/s | Accel mm/s² | Home count | Delta microsteps | Operator comment |
|---:|---:|---:|---:|---|
|150|750|-10761|0|None|
|200|750|-10761|0|noise during whole pass|
|250|750|-10762|-1|a lot of noise|
|250|1000|-10761|+1|same, a lot of noise|
|250|1500|-10761|0|same noise. not getting worse|

Final cumulative zero, max absolute stage discrepancy 1 microstep (0.0125 mm). Ten meters of test traversals. 250 mm/s at 750 mm/s² is kinematically attainable over 200 mm even with minimum cruise ratio 0.5 (ideal isolated move ceiling sqrt(750*200*0.5)=273.86 mm/s); actual velocity was not independently instrumented. No substantial net lost motion detected; not proof of zero individual lost steps or sustained thermal reliability. High-speed noise noted, source not isolated. No further mechanical stress tests required for bounded C3. Prior Y acceleration onset between 2000 and 3000 at 150 mm/s remains valid for substantial net lost motion, not a guarantee of zero error below it. X tested 250/5000.

Proposed initial everyday firmware limits 150 mm/s, 1000 mm/s² (subject to joint shaper fits and verification print); 750 mm/s² alternative if fit/print warrants. Retain SCV5, minimum cruise ratio 0.5, Z limits, C2 calibrations and full per-print mesh. No permanent motion changes accepted yet. Finalize separate X/Y joint fits using installed pinned Klipper helper and reconcile active Orca profile. Gantry repair deferred. All sensor acquisition complete.
