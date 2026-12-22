#!/usr/bin/env python3
"""Mom vs Dad in the Fennec Studio 3D engine: 3 situations -> episode.json (10 lines, ~35 s).
python studio3d/momdad3d.py sick,spider,puppy episode.json"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'momdad'))
from situations import SITS
MOM, DAD, KID = 6, 7, 14
ROOM = dict(bedroom='oda', living='salon', kitchen='mutfak', yard='park', car='sehir')
PLACE = dict(snow='kar', beach='plaj')   # the kid already says where we are
KEEP = {'TV', 'OK', 'DVD', 'USB', 'AM', 'PM'}


def say(t):
    """one spoken sentence per scene: inner stops become commas, SHOUTING becomes normal words for the voice"""
    t = re.sub(r'\b[A-Z]{2,}\b', lambda m: m[0] if m[0] in KEEP else m[0].lower(), t.strip())
    t = re.sub(r"(?<=[A-Za-z])'S\b", "'s", t)
    t = re.sub(r'(?<=\w )A(?= [a-z])', 'a', t).replace('straight As', "straight A's").replace('straight as', "straight A's")
    t = t.replace('...', '…'); end = '?' if '?' in re.split(r'[.!?…]+\s+', t)[-1] else '!' if t.endswith('!') else '.'
    t = re.sub(r'[.!?…]+\s+…?(\w)', lambda m: ', ' + m[1], t.rstrip('.!?… ')) 
    t = re.sub(r'(?<!^)\b(?!I\b|I\'|Mom|Dad|Santa|Steve|Grandma|WiFi|Google)([A-Z])([a-z]+)', lambda m: m[1].lower() + m[2], t)
    t = t[0].upper() + t[1:] + end
    return LONGER.get(t, t)


# the engine joins sentences shorter than 14 letters with the next one: give them a few more words
LONGER = {
    "I'm hungry!": "Mom, Dad, I'm hungry!", "It's snowing!": "Look, it's snowing!", "It's raining.": "Oh no, it's raining.",
    "I'm cold!": "Brrr, I'm so cold!", 'Wait, today?': 'Wait, that is today?', 'Boo!': 'Boo, did that help?'}


def episode(keys):
    k = []
    for q in keys:
        s = SITS[q]; p = PLACE.get(q, ROOM[s['room']])
        k += [[p, KID, MOM, say(s['kid'])], [p, MOM, KID, say(s['mom'][1])], [p, DAD, KID, say(s['dad'][1])]]
    k.append([k[-1][0], KID, DAD, 'So, who did it better, Mom or Dad?'])
    return dict(muzik='neseli', kart=k)


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        for q in SITS: print(q, [l[3] for l in episode([q])['kart'][:3]])
    else: json.dump(episode(sys.argv[1].split(',')), open(sys.argv[2], 'w'), indent=1)
