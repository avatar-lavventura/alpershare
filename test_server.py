"""Run: python test_server.py"""
from server import decode_img

assert decode_img("data:image/png;base64,aGk=") == ("image/png", b"hi")
assert decode_img("data:application/zip;base64,aGk=") == ("application/octet-stream", b"hi")
# never served as HTML, so a shared page cannot run script on this origin
assert decode_img("data:text/html;charset=utf-8;base64,aGk=") == ("application/octet-stream", b"hi")
assert decode_img("data:text/plain,hi") is None
assert decode_img("data:image/png;base64,***") is None
print("ok")
