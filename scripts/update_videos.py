"""Refresh videos.json from the channel's public YouTube feed (no key or sign-in needed).

The feed only lists the newest 15 uploads, so videos already in videos.json are kept.
To drop one from the website (deleted or out of date), add its id to "hidden" in videos.json.
"""
import json
import pathlib
import urllib.request
import xml.etree.ElementTree as ET

CHANNEL = "UC6JXMdW7eFrRgUBQJR3yHiw"
PATH = pathlib.Path(__file__).resolve().parent.parent / "videos.json"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}"
with urllib.request.urlopen(url, timeout=30) as r:
    feed = ET.fromstring(r.read())

data = json.loads(PATH.read_text()) if PATH.exists() else {}
videos = {v["id"]: v for v in data.get("videos", [])}
for entry in feed.findall("a:entry", NS):
    vid = entry.findtext("yt:videoId", namespaces=NS)
    title = entry.findtext("a:title", "", NS).replace("#shorts", "").strip()
    day = entry.findtext("a:published", "", NS)[:10]
    videos[vid] = {"id": vid, "title": title, "date": day}

out = {"hidden": data.get("hidden", []),
       "videos": sorted(videos.values(), key=lambda v: (v["date"], v["id"]), reverse=True)}
PATH.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(out["videos"]), "videos")
