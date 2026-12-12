# Motion Curve & Rigging Patterns Reference

Use these verified formulas and schemas when authoring motion curves, 2.5D mesh deformations, and Director QA reports.

## 1. Deterministic Motion Curve Contracts

Keep motion curves decoupled from rendering and lock them with `sha256sum > curves.sha256`. When polyglot runtimes (Tonyu2, pMetaPost/upMetaPost, Nadesiko3, Ruby WASM, TypeScript, Pyxel) are unavailable in a clean environment, reproduce identical tables in Python and lock the output hashes.

### Cyclic Gait (`gait.json`, 24 frames/cycle)

- Fields per frame: `frame`, `hip`, `left`, `right`, `shoulder`, `heel`, `toe`, `chest`.
- Symmetry invariant: `abs(left + right) < 1e-8` for every frame.
- World-space foot contact anchoring: lock the stance foot in world `z` during contact (`phase < 0.5`) and advance only during swing (`phase >= 0.5`) via `stride.dat` so feet never slide on the ground plane.

### Bezier Limb Curves (`stride.dat`, `lift.dat`, 101 samples)

- `stride.dat`: 2-column `(advance, height)` curve from `[0, 0]` to `[1, 0]` with monotonically non-decreasing `advance` (`np.all(np.diff(s[:, 0]) >= 0)`).
- `lift.dat`: 1-column smooth anticipation-and-overshoot easing curve in `[0, 1]` with slight negative dip at start for weight anticipation.

### Neck / Head Track (`newneck.json`, 92 samples)

- Rows `[t, yaw, pitch, nod]` driven by smoothstep `S = t*t*(3 - 2*t)` plus subtle sinusoidal secondary sway.

### Damped-Spring Secondary Motion (`ruby.dat`, 92 samples)

- Rows `[t, smooth_t, jaw, wrist, curl, thumb]`.
- Damped impulse response at impact timestamps `events`:
  `sum(power * exp(-6 * dt) * sin(17 * dt))` for `dt = max(sec - event, 0)`.
- Delay thumb wrap (`thumb`) slightly after finger curl (`curl`) for organic hand closure.

### Micro-Jitter & Breathing (`micro.json`, N = total frames)

- Seeded deterministic Perlin/simplex noise `[jitterX, jitterY, breath]` applied with tiny amplitude (`~0.003-0.006` normalized UV) so no character shot ever reads as a frozen still.

### Ballistic Impact & Bounce Contacts (`star.json`, shot frames)

- Fields `{gap, drift, yaw, flash}` with `gap >= 0` everywhere.
- Parabolic bounce helper: `4 * height * d * (duration - d) / (duration**2)` for `0 <= d < duration`.
- Exact zero-gap contact frames (`gap == 0`) drive synchronized impact flashes, spark bursts, damped wrist recoil, and audio chime onsets.

## 2. 2.5D Mesh Rigging & Compositing Patterns

- **Depth-map parallax**: Build a normalized mesh grid `(x, y)` on `[0, 1]` (e.g., `193 x 109`), compute `z = 1 - k * dep - 0.025 * y`, and project `U = W * (0.5 + ((x - 0.5) * zoom + mx + dx * (1 + dep * 0.55)) / Z)`.
- **Localized deformation fields**:
  - Super-Gaussian `G(cx, cy, w, h) = exp(-((x-cx)/w)**4 - ((y-cy)/h)**4)` for flat-topped regions (head, forearm, palm).
  - Gaussian `ball(cx, cy, w, h) = exp(-((x-cx)/w)**2 - ((y-cy)/h)**2)` for soft falloff (jaw, iris, cheek, finger tips).
- **Procedural eyelid blink**: Sample upper and lower skin strips along curved lid margins in source texture space, apply Gaussian horizontal smoothing, add a subtle lash-edge shadow crease, and composite before mesh rasterization.
- **Skin-albedo-masked bounce light**: Mask warm additive bounce glow by `(R - B) / 65` clamped to `[0, 1]` so colored light reflects naturally off warm skin without washing out cool backgrounds.
- **Ground reflection & splash**: Vertically flip the composited actor sheet around the foot baseline, blur softly, paste at ~42% alpha, and overlay expanding ellipses + `splash_sheet.py` droplet streaks at step timestamps.

## 3. Director QA JSON Schema

Every delivery MUST emit a QA JSON report containing:

- `image_method`: Honest technical disclosure (e.g. `"2.5D projected textured mesh, not fully modelled 3D"`).
- `executed`: List of actual engines/stages run in this build.
- `reused`: List of reused textures, motion samples, source shots, or stream-copied audio.
- `original_aac_bitstream_verified` & `audio_sha256`: Required when replacing shots in an existing video (`-c:a copy`).
- `new_shot_frames_inclusive`: `[start_frame, end_frame]` for shot-replacement builds.
- `cadence`: `fps`, `time_base`, `decoded_frames`, `first_pts`, `frame_count_ok`, `cadence_ok`, `ok`, `max_cadence_error_ms`, `bad_frame_count`, `first_bad_frame_indices`.
- `temporal`: `frames`, `last_seconds`, `minimum_adjacent_mean_abs_diff_480x270`, `peak_mean_delta`, `peak_chroma_delta`, `events` (`planned_cut_detected`), `planned_cuts_not_detected`, `visual_review_required: true`.
