import json, os, re, sys, datetime
m = re.search(r'instagram\.com/(?:[\w.]+/)?(p|reels?|tv)/([\w-]+)', os.environ.get('CLIP_URL', ''), re.I)
if not m:
    sys.exit('Not an Instagram post/reel link: %r' % os.environ.get('CLIP_URL'))
kind = m.group(1).lower()
kind = 'reel' if kind.startswith('reel') else kind
url = 'https://www.instagram.com/%s/%s/' % (kind, m.group(2))
clips = json.load(open('clips.json'))
clips = [c for c in clips if c.get('url', '').split('?')[0].rstrip('/') + '/' != url]  # dedupe / remove
if os.environ.get('ACTION') == 'add-clip':
    note = (os.environ.get('CLIP_NOTE') or '').strip()[:140]
    clips.append({'url': url, 'note': note,
                  'added': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')})
json.dump(clips, open('clips.json', 'w'), indent=1)
print('%s -> %d clips' % (os.environ.get('ACTION'), len(clips)))
