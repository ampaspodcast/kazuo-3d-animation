#!/usr/bin/env python3
"""Rakit klip animasi anak jadi MP4 vertikal 1080x1920."""
import argparse, subprocess, sys, os
def main():
    p=argparse.ArgumentParser(description="Kazuo 3D render")
    p.add_argument("--example", choices=["bara","eko","derek"])
    p.add_argument("--clips", nargs="*", default=[])
    p.add_argument("--title", default="Kazuo Studio")
    p.add_argument("--out", default="output/video.mp4")
    p.add_argument("--dry-run", action="store_true")
    a=p.parse_args()
    print(f"title={a.title} example={a.example} clips={a.clips} out={a.out}")
    if a.dry_run:
        print("dry-run OK"); return 0
    if not a.clips:
        print("tidak ada klip", file=sys.stderr); return 1
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    inputs=[]
    for c in a.clips: inputs+=["-i",c]
    fc="".join(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=24[v{i}];" for i in range(len(a.clips)))
    fc+="".join(f"[v{i}]" for i in range(len(a.clips)))+f"concat=n={len(a.clips)}:v=1:a=0[v]"
    cmd=["ffmpeg","-y",*inputs,"-filter_complex",fc,"-map","[v]","-c:v","libx264","-pix_fmt","yuv420p",a.out]
    print(" ".join(cmd)); return subprocess.call(cmd)
if __name__=="__main__": raise SystemExit(main())
