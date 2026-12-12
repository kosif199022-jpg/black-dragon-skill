# Sources & licences — StarParcel V6 upgrade

Owner order 2026-12-12: use all four repos (Red Rose, Golden Dragon,
White Rose, Living Pen) to develop this skill. All V6 code is original
re-implementation of ideas/formulas; no literal copying, no secrets,
no book texts/scans, no copyleft embedding.

- Living Pen (github.com/kosif199022-jpg/living-pen, local
  ~/workspace/living-pen-build/engine + custom-skills/living-pen):
  MIT licence. Used: motion_tracks springs/eases, film_camera
  parallax/handheld/log-zoom, squash_stretch, film_motionstack tokens,
  film_check core rules, pen_director critique idea, barcut beat snap.
- White Rose (github.com/kosif199022-jpg/white-rose, local
  ~/workspace/white-rose): owner-internal, no root LICENSE found.
  Used: video_cadence, temporal_review, motion.procedural,
  three.meshkit, visual.notan (Ross 1907 public domain),
  film.edljson/showreel/samplecut/movelib/springseq contracts.
  Not used: render.pathtrace (spheres/planes only, no mesh/texture).
- Red Rose (golden-dragon-alloy-private/red-rose, local
  custom-skills/red-rose): owner-private, no LICENSE declared;
  style packs/book schools excluded. Used: rig two-bone IK + gait,
  camera depth factor, attached_motion cage Jacobian,
  verify_media/reel_craft container+audio-MD5 checks,
  disney_principles (staging copy) squash/anticipation/jerk.
- Golden Dragon (golden-dragon-alloy-private): no full local clone;
  represented locally by the Red Rose skill + staging extras above.
- Maharat Al-Dua delivery_gate (owner skill): audio packet-hash
  identity + framemd5 + black-frame rejection pattern.
