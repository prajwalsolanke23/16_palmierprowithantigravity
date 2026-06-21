import urllib.request
import json
import os

def mcp_call(method, args):
    req = urllib.request.Request('http://127.0.0.1:19789/mcp', method="POST")
    req.add_header('Content-Type', 'application/json')
    data = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": method, "arguments": args}})
    try:
        with urllib.request.urlopen(req, data=data.encode()) as response:
            res_str = response.read().decode()
            if not res_str: return None
            res = json.loads(res_str)
            if 'error' in res:
                print(f"Error calling {method}: {res['error']}")
                return None
            content = res.get('result', {}).get('content', [])
            if not content: return None
            text = content[0]['text']
            try: return json.loads(text)
            except: return text
    except Exception as e:
        print(f"HTTP Error: {e}")
        return None

# 1. Clear timeline correctly
timeline_check = mcp_call("get_timeline", {})
if isinstance(timeline_check, dict) and 'tracks' in timeline_check:
    num_tracks = len(timeline_check['tracks'])
    if num_tracks > 0:
        print(f"Clearing {num_tracks} existing tracks...")
        mcp_call("remove_tracks", {"trackIndexes": list(range(num_tracks))})
print("Timeline cleared.")

# 2. Fetch Media IDs
media = mcp_call("get_media", {})
acdc_id = None
images = []

if isinstance(media, dict) and 'entries' in media:
    for item in media['entries']:
        if item.get('type') == 'audio' and 'Back in Black' in item.get('name', ''):
            acdc_id = item['id']
        elif item.get('type') == 'image':
            images.append(item['id'])

if len(images) < 22:
    print(f"Need 22 images, found {len(images)}. Padding array...")
    while len(images) < 22 and len(images) > 0:
        images.append(images[len(images) % len(images)])

# 3. Add Continuous Audio Track (0-60 seconds, 1800 frames)
if acdc_id:
    mcp_call("add_clips", {"entries": [{"mediaRef": acdc_id, "startFrame": 0, "durationFrames": 1800}]})

# 4. Build Video Clips Array
video_clips = []
track_b_clips = [] # Only used for Act IV crossfades now

# ACT I: The Crash (Images 0-3, Frames 0-450)
# Hard cuts instead of crossfades!
t = 0
for i in range(4):
    dur = 112 if i < 3 else 114 # 450 frames / 4
    video_clips.append({"mediaRef": images[i], "startFrame": t, "durationFrames": dur})
    t += dur

# ACT II: The Will to Survive (Images 4-9, Frames 450-900)
# Hard cuts
for i in range(4, 10):
    video_clips.append({"mediaRef": images[i], "startFrame": t, "durationFrames": 75})
    t += 75

# ACT III: The Hustle (Images 10-17, Frames 900-1350)
# Rapid 15-frame looping montage!
hustle_images = images[10:18]
hustle_idx = 0
while t < 1350:
    dur = 15
    if t + dur > 1350:
        dur = 1350 - t
    video_clips.append({"mediaRef": hustle_images[hustle_idx % len(hustle_images)], "startFrame": t, "durationFrames": dur})
    t += dur
    hustle_idx += 1

# ACT IV: The Horizon (Images 18-21, Frames 1350-1800)
# Keep majestic crossfades for the soaring chorus
video_clips.append({"mediaRef": images[18], "startFrame": 1350, "durationFrames": 157})
track_b_clips.append({"mediaRef": images[19], "startFrame": 1447, "durationFrames": 157})
video_clips.append({"mediaRef": images[20], "startFrame": 1544, "durationFrames": 157})
track_b_clips.append({"mediaRef": images[21], "startFrame": 1641, "durationFrames": 159})

mcp_call("add_clips", {"entries": video_clips})
mcp_call("add_clips", {"entries": track_b_clips})

# 5. Add Text Overlays
texts = [
    {"startFrame": 30, "durationFrames": 170, "content": "L O C A T I O N :  S O L  3 6", "fontName": "Montserrat", "fontSize": 80, "color": "#FFFFFF", "transform": {"centerX": 0.5, "centerY": 0.85}},
    {"startFrame": 230, "durationFrames": 170, "content": "S T A T U S :  S T R A N D E D", "fontName": "Montserrat", "fontSize": 80, "color": "#FFFFFF", "transform": {"centerX": 0.5, "centerY": 0.85}},
    {"startFrame": 480, "durationFrames": 170, "content": "O X Y G E N  C R I T I C A L", "fontName": "Montserrat", "fontSize": 100, "color": "#FF4444", "transform": {"centerX": 0.5, "centerY": 0.15}},
    {"startFrame": 700, "durationFrames": 150, "content": "A D A P T I N G", "fontName": "Montserrat", "fontSize": 100, "color": "#FFFFFF", "transform": {"centerX": 0.5, "centerY": 0.15}},
    {"startFrame": 1000, "durationFrames": 250, "content": "N O  R E S C U E .", "fontName": "Montserrat", "fontSize": 120, "color": "#FFFFFF", "transform": {"centerX": 0.5, "centerY": 0.5}},
    {"startFrame": 1400, "durationFrames": 350, "content": "S U R V I V E", "fontName": "Montserrat", "fontSize": 180, "color": "#FFFFFF", "transform": {"centerX": 0.5, "centerY": 0.5}}
]
mcp_call("add_texts", {"entries": texts})

# 6. Apply Transforms and Keyframes
timeline = mcp_call("get_timeline", {})
if isinstance(timeline, dict) and 'tracks' in timeline:
    for track in timeline['tracks']:
        for clip in track.get('clips', []):
            start = clip['startFrame']
            ctype = clip.get('mediaType')
            cid = clip['id']
            dur = clip['durationFrames']
            
            if ctype == 'image':
                # Act I (Zero Gravity Drifts - X axis)
                if start < 450:
                    # Exposure Ducking: No heavy text here, standard opacity
                    mcp_call("set_clip_properties", {"clipIds": [cid], "transform": {"width": 1.15, "height": 1.15}})
                    mcp_call("set_keyframes", {"clipId": cid, "property": "position", "keyframes": [[0, -0.08, 0.0, "smooth"], [dur, 0.08, 0.0, "smooth"]]})

                # Act II (Zero Gravity Drifts - Y axis)
                elif start >= 450 and start < 900:
                    mcp_call("set_clip_properties", {"clipIds": [cid], "transform": {"width": 1.15, "height": 1.15}})
                    mcp_call("set_keyframes", {"clipId": cid, "property": "position", "keyframes": [[0, 0.0, -0.08, "smooth"], [dur, 0.0, 0.08, "smooth"]]})

                # Act III (The Hustle Rapid Punch-Ins)
                elif start >= 900 and start < 1350:
                    # Exposure ducking: From 1000 to 1250 we have "NO RESCUE." on screen
                    base_opacity = 0.6 if 1000 <= start <= 1250 else 1.0
                    mcp_call("set_clip_properties", {"clipIds": [cid], "opacity": base_opacity})
                    mcp_call("set_keyframes", {"clipId": cid, "property": "scale", "keyframes": [[0, 1.0, 1.0, "linear"], [dur, 1.06, 1.06, "linear"]]})

                # Act IV (Majestic Zooms)
                elif start >= 1350:
                    # Exposure ducking: From 1400 to 1750 we have "SURVIVE" on screen. 
                    # Act 4 clips are long, so we must animate the opacity down instead of static!
                    fade_keys = []
                    # Basic crossfade in if overlapping
                    if start > 1350:
                        fade_keys.append([0, 0.0, "linear"])
                        fade_keys.append([60, 1.0, "linear"])
                    else:
                        fade_keys.append([0, 1.0, "linear"])
                    
                    # Duck exposure to 0.6 while text is on screen (1400-1750)
                    # Convert timeline global frames to clip-relative frames!
                    clip_text_start = max(0, 1400 - start)
                    clip_text_end = min(dur, 1750 - start)
                    
                    if clip_text_start < dur and clip_text_end > 0:
                        fade_keys.append([clip_text_start, 0.6, "smooth"])
                        if clip_text_end < dur:
                            fade_keys.append([clip_text_end, 1.0, "smooth"])
                    
                    mcp_call("set_keyframes", {"clipId": cid, "property": "opacity", "keyframes": fade_keys})
                    mcp_call("set_keyframes", {"clipId": cid, "property": "scale", "keyframes": [[0, 1.0, 1.0, "smooth"], [dur, 1.05, 1.05, "smooth"]]})

            elif ctype == 'text':
                mcp_call("set_keyframes", {"clipId": cid, "property": "opacity", "keyframes": [[0, 0.0, "linear"], [20, 1.0, "linear"]]})

print("Director's Cut Hotfix timeline successfully completed.")
