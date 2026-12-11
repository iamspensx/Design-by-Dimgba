"""Run by GitHub Actions after each save.

For every piece in content/works.json without a preview, it shrinks the upload to a web
size (2000px, JPG), makes a 900px-wide preview, and fills in width and height.
Videos get a preview frame. Testimonial photos are cut down to 300px.
"""
import json, os, re, subprocess
from PIL import Image, ImageOps, ImageStat

Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = (".jpg", ".jpeg", ".png", ".webp")


def path(p):
    return os.path.join(ROOT, p.lstrip("/"))


def flatten(im):
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        a = im.split()[3]
        mask = a.point(lambda v: 255 if v > 128 else 0)
        lum = ImageStat.Stat(im.convert("L"), mask=mask).mean[0] if mask.getbbox() else 0
        base = Image.new("RGB", im.size, (20, 20, 20) if lum > 160 else (245, 245, 245))
        base.paste(im, mask=a)
        return base
    return im.convert("RGB")


def web_image(item):
    src = item["src"].lstrip("/")
    full = path(src)
    stem = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(src))[0].lower()).strip("-")
    out = f"work/{stem}.jpg"
    im = flatten(Image.open(full))
    big = im.copy()
    big.thumbnail((2000, 2000) if big.height < 2.5 * big.width else (1000, 10000), Image.LANCZOS)
    big.save(path(out), quality=82, optimize=True, progressive=True)
    if os.path.abspath(full) != os.path.abspath(path(out)):
        os.remove(full)
    t = big.copy()
    if t.width > 900:
        t = t.resize((900, round(t.height * 900 / t.width)), Image.LANCZOS)
    t.save(path(f"work/{stem}-t.jpg"), quality=80, optimize=True, progressive=True)
    item.update(src=out, thumb=f"work/{stem}-t.jpg", w=big.width, h=big.height)


def web_video(item):
    src = item["src"].lstrip("/")
    stem = os.path.splitext(src)[0]
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", path(src)], capture_output=True, text=True).stdout.strip().split(",")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", path(src), "-frames:v", "1", "-q:v", "3",
                    path(stem + "-t.jpg")], check=True)
    item.update(src=src, thumb=stem + "-t.jpg", w=int(info[0]), h=int(info[1]))


def main():
    changed = False
    wf = path("content/works.json")
    works = json.load(open(wf))
    for item in works:
        src = (item.get("src") or "").lstrip("/")
        if src.lower().endswith(".mp4") and "sound" not in item and os.path.exists(path(src)):
            # a video with an audio track gets the sound button on its card
            a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", path(src)], capture_output=True, text=True).stdout.strip()
            item["sound"] = bool(a)
            changed = True
        if src and not item.get("type"):
            item["type"] = "Video" if src.lower().endswith(".mp4") else "Design"
            changed = True
        if src and not item.get("category"):
            t = (item.get("type") or "").lower()
            item["category"] = {"website": "UI/UX", "ui/ux": "UI/UX", "packaging": "Packaging", "3d render": "Packaging",
                                "video": "Motion & Video", "motion": "Motion & Video", "logo animation": "Motion & Video",
                                "logo": "Logo & Branding", "branding": "Logo & Branding"}.get(t, "Print & Social")
            changed = True
        if not src or (item.get("thumb") and item.get("w") and item.get("h")):
            continue
        if not os.path.exists(path(src)):
            print("missing file:", src)
            continue
        try:
            (web_video if src.lower().endswith(".mp4") else web_image)(item)
            changed = True
            print("prepared", item["src"])
        except Exception as e:  # keep going for the rest
            print("could not prepare", src, e)
    if changed:
        json.dump(works, open(wf, "w"), indent=2)
        open(wf, "a").write("\n")

    tf = path("content/testimonials.json")
    tests = json.load(open(tf))
    tchanged = False
    for q in tests:
        p = (q.get("photo") or "").lstrip("/")
        # only real testimonial photos become small round faces; client cards keep their work image
        if q.get("quote") and p and p.lower().endswith(IMG) and os.path.exists(path(p)) and os.path.getsize(path(p)) > 150_000:
            im = flatten(Image.open(path(p)))
            im = ImageOps.fit(im, (300, 300), Image.LANCZOS)
            out = os.path.splitext(p)[0] + "-face.jpg"
            im.save(path(out), quality=85)
            os.remove(path(p))
            q["photo"] = out
            tchanged = True
    if tchanged:
        json.dump(tests, open(tf, "w"), indent=2)
        open(tf, "a").write("\n")


if __name__ == "__main__":
    main()
