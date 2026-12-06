import sys


def caesar():
    if len(sys.argv) != 4:
        raise ValueError('Expected mode, text and shift.')
    mode, text, shift = sys.argv[1:]
    shift = int(shift)
    if any(character.isalpha() and not (
            'a' <= character <= 'z' or 'A' <= character <= 'Z'
    ) for character in text):
        raise ValueError('The script does not support your language yet.')
    if mode == 'decode':
        shift = -shift
    result = []
    for character in text:
        if 'a' <= character <= 'z':
            result.append(chr((ord(character) - ord('a') + shift) % 26 + ord('a')))
        elif 'A' <= character <= 'Z':
            result.append(chr((ord(character) - ord('A') + shift) % 26 + ord('A')))
        else:
            result.append(character)
    print(''.join(result))


if __name__ == '__main__':
    caesar()
