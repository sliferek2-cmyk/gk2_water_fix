"""Water workaround for exact supported input hashes, without replacing other mods."""
import hashlib

OLD = bytes.fromhex('28 D0 37 00 06 6F CD 37 00 06 2A')
NEW = bytes.fromhex('18 00 00 00 00 00 00 00 00 00 2A')

# Input SHA-256: (file offset, expected output SHA-256, variant)
SUPPORTED = {
    'bebea4deae1e879bb3ff5231acb9ffb81c16a750972a76d51f6511ea3ffac116': (0x11450E, 'c6b80d04085261fc2ba9f59b8fbac6589e959a643780fa8a69a2c9ffdfba277b', 'water'),
    '0c66f30b06cb7f22e0ddfa00229dad09544355e41f65e3f62fdaffc7d454bc96': (0x11450E, '8bcfd0a8497782bc680ae5184ae5cd43bab0b271fc6b3f71133bfd30cbace70f', 'water+quicksave-v1'),
    '778a97b34dec230876a3bab1f66108c30621ef32b50a7bb70e76e44653a4241f': (0x11470E, '7f8170ceee77ca3750aae1532a989f696742ecccb16491090dffb3f52099dfa4', 'water+quicksave-v2'),
}

def water_patch(original: bytes) -> bytes:
    digest = hashlib.sha256(original).hexdigest()
    if digest not in SUPPORTED:
        raise ValueError('Unsupported input SHA-256; do not bypass the version check')
    offset, expected, _ = SUPPORTED[digest]
    if original[offset:offset+len(OLD)] != OLD:
        raise ValueError('Unexpected original water IL')
    patched = original[:offset] + NEW + original[offset+len(OLD):]
    if hashlib.sha256(patched).hexdigest() != expected:
        raise ValueError('Unexpected output SHA-256')
    return patched
