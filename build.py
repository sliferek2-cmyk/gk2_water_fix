"""Build the water workaround from an original or supported QuickSave DLL."""
import argparse
import hashlib
from pathlib import Path
from src.gk2_water import water_patch, SUPPORTED

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--out', type=Path, default=Path(__file__).resolve().parent / 'build' / 'Assembly-CSharp.dll')
    args = parser.parse_args()
    if args.input.resolve() == args.out.resolve() or args.out.exists():
        parser.error('Output must be a new file, never overwrite the input or another file.')
    data = args.input.read_bytes()
    result = water_patch(data)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('xb') as f:
        f.write(result)
    print('PASS:', SUPPORTED[hashlib.sha256(data).hexdigest()][2])
    print('SHA256:', hashlib.sha256(result).hexdigest())
    print('Output:', args.out)

if __name__ == '__main__':
    main()
