# AM 1229: parse bedros transcript from saved file
import json
outer = json.load(open('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/am_tr_bedros_1229.txt'))
inner = json.loads(outer['content'][0]['text'])
print('title:', inner.get('title'))
print('duration:', inner.get('duration'))
print('segments:')
for s in inner['transcript']['segments']:
    print('  [%0.1f-%0.1f] %s' % (s['start'], s['end'], s['text']))
