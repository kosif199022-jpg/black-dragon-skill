#!/usr/bin/env python3
"""StarParcel V6 QA CLI: python3 qa_v6.py FILM.mp4 [--fps 48] [--frames 420]
[--cuts 96,188,316] [--audio-source ORIGINAL.mp4]"""
import argparse, json, sys
from starparcel_v6.qa_gates import full_qa
ap=argparse.ArgumentParser(); ap.add_argument('film')
ap.add_argument('--fps',type=float); ap.add_argument('--frames',type=int)
ap.add_argument('--cuts',default=''); ap.add_argument('--audio-source')
a=ap.parse_args()
cuts=[int(x) for x in a.cuts.split(',') if x]
r=full_qa(a.film,a.fps,a.frames,cuts,a.audio_source)
print(json.dumps(r,ensure_ascii=False,indent=2)); sys.exit(0 if r['ok'] else 1)
