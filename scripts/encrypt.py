#!/usr/bin/env python3
"""
Yian Encryption - 加密解密工具
加密算法：每10个字符为单位，按指定顺序重排
"""

import argparse
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

ENCRYPT_ORDER = [9, 4, 7, 2, 5, 0, 8, 3, 6, 1]
DECRYPT_ORDER = [5, 9, 3, 7, 1, 4, 8, 2, 6, 0]


def yian_cipher(text, action="encrypt"):
    order = ENCRYPT_ORDER if action == "encrypt" else DECRYPT_ORDER
    result = []

    for i in range(0, len(text), 10):
        group = text[i:i+10]

        if len(group) < 10:
            result.append(group)
            continue

        result.append(''.join(group[order[j]] for j in range(10)))

    return ''.join(result)


def main():
    parser = argparse.ArgumentParser(description='Yian Encryption 加密解密工具')
    parser.add_argument('--text', required=True, help='要加密或解密的文本')
    parser.add_argument('--action', required=True, choices=['encrypt', 'decrypt'], 
                        help='操作类型：encrypt（加密）或 decrypt（解密）')
    
    args = parser.parse_args()
    
    try:
        result = yian_cipher(args.text, args.action)
        output = {
            "status": "success",
            "action": args.action,
            "input": args.text,
            "output": result,
            "length": len(result)
        }
        print(json.dumps(output, ensure_ascii=False))
    except Exception as e:
        output = {
            "status": "error",
            "error": str(e)
        }
        print(json.dumps(output, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()
