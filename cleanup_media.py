import urllib.request
import json
def mcp_call(method, args):
    req = urllib.request.Request('http://127.0.0.1:19789/mcp', method="POST")
    req.add_header('Content-Type', 'application/json')
    data = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": method, "arguments": args}})
    try:
        with urllib.request.urlopen(req, data=data.encode()) as response:
            res_str = response.read().decode()
            if not res_str: return None
            res = json.loads(res_str)
            if 'error' in res: return None
            content = res.get('result', {}).get('content', [])
            if not content: return None
            text = content[0]['text']
            try: return json.loads(text)
            except: return text
    except Exception as e: return None

media = mcp_call("get_media", {})
ids_to_delete = []
if isinstance(media, dict) and 'entries' in media:
    for item in media['entries']:
        name = item.get('name', '')
        if name.startswith('processed_') or name.startswith('shake_') or name.startswith('exterior_') or name.startswith('interior_'):
            ids_to_delete.append(item['id'])

if ids_to_delete:
    mcp_call("delete_media", {"assetIds": ids_to_delete})

# get fresh count
media = mcp_call("get_media", {})
if isinstance(media, dict) and 'entries' in media:
    print(f"Total remaining files: {len(media['entries'])}")
