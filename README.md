# 🔐 Yian Encryption

> 一个基于字符位置置换的轻量级加密解密工具，专为 Claude Code Skill 设计。

## 📖 简介

Yian Encryption（Yian 密码）是一种基于**固定分组位置置换**的加密算法。它将输入文本按每 10 个字符为一组，按照预设的置换顺序重新排列字符位置，从而实现加密效果。解密时使用逆映射还原原文，确保加密与解密完全对称。

该工具同时支持英文、中文及其他 Unicode 字符，以单个字符（而非字节）为处理单位。

## ✨ 特性

- **分组置换加密** — 每 10 个字符为一个分组，独立进行位置置换
- **对称可逆** — 加密和解密使用互逆的映射表，确保数据无损还原
- **多语言支持** — 英文、中文、emoji 等 Unicode 字符均按单字符处理
- **零依赖** — 仅使用 Python 标准库，无需安装任何第三方包
- **JSON 输出** — 结果以结构化 JSON 格式返回，便于程序集成
- **Claude Code Skill** — 可作为 Claude Code 的技能插件直接调用

## 🔧 环境要求

- Python 3.x
- 无额外依赖（仅使用 `argparse`、`json`、`sys`、`io` 标准库模块）

## 🚀 快速开始

### 加密文本

```bash
python scripts/encrypt.py --text "ABCDEFGHIJ" --action encrypt
```

输出：

```json
{
  "status": "success",
  "action": "encrypt",
  "input": "ABCDEFGHIJ",
  "output": "JEHCFAIDGB",
  "length": 10
}
```

### 解密文本

```bash
python scripts/encrypt.py --text "JEHCFAIDGB" --action decrypt
```

输出：

```json
{
  "status": "success",
  "action": "decrypt",
  "input": "JEHCFAIDGB",
  "output": "ABCDEFGHIJ",
  "length": 10
}
```

### 中文加密

```bash
python scripts/encrypt.py --text "今天天气真不错呀你好" --action encrypt
```

中文字符同样以 10 个字符为一组，按相同规则进行位置置换。

## 📐 算法原理

### 核心思路

Yian Cipher 采用**固定位置置换**策略：将明文按 10 个字符分组，然后按照预定义的顺序重新排列每组中的字符。

### 置换映射表

**加密顺序：**

```
原始位置:  0  1  2  3  4  5  6  7  8  9
取字符于:  9  4  7  2  5  0  8  3  6  1
```

即：加密后第 0 位取原文第 9 位字符，第 1 位取原文第 4 位字符，以此类推。

**解密顺序（逆映射）：**

```
原始位置:  0  1  2  3  4  5  6  7  8  9
取字符于:  5  9  3  7  1  4  8  2  6  0
```

### 分组处理示例

以 `ABCDEFGHIJ` 为例，加密过程如下：

```
原文:     A   B   C   D   E   F   G   H   I   J
位置:     0   1   2   3   4   5   6   7   8   9

加密取序: [9] [4] [7] [2] [5] [0] [8] [3] [6] [1]
结果:     J   E   H   C   F   A   I   D   G   B
```

### 尾部处理

当文本长度不是 10 的整数倍时，末尾不足 10 个字符的部分将**保持原样不变**。

```
示例: "ABCDEFGHIJKLM"（13 个字符）
      ├── "ABCDEFGHIJ" → 加密为 "JEHCFAIDGB"
      └── "KLM"        → 保持原样 "KLM"
结果: "JEHCFAIDGBKLM"
```

## 📂 项目结构

```
yian-encryption/
├── README.md              # 项目说明文档（本文件）
├── SKILL.md               # Claude Code Skill 定义文件
└── scripts/
    └── encrypt.py         # 加密解密核心脚本
```

## 🛠️ 命令行参数

| 参数 | 必填 | 说明 |
|------|------|------|
| `--text` | 是 | 要加密或解密的文本内容 |
| `--action` | 是 | 操作类型：`encrypt`（加密）或 `decrypt`（解密） |

## 📋 更多示例

### 完整加密解密验证流程

```bash
# 第一步：加密
python scripts/encrypt.py --text "TEST123456" --action encrypt
# 输出: {"status": "success", "action": "encrypt", "input": "TEST123456", "output": "614S2T5T3E", "length": 10}

# 第二步：解密验证
python scripts/encrypt.py --text "614S2T5T3E" --action decrypt
# 输出: {"status": "success", "action": "decrypt", "input": "614S2T5T3E", "output": "TEST123456", "length": 10}
```

### 超过 10 个字符的长文本

长文本会被自动分成多个 10 字符的块分别处理：

```bash
python scripts/encrypt.py --text "ABCDEFGHIJKLMNOPQRST" --action encrypt
# 前10位 "ABCDEFGHIJ" → "JEHCFAIDGB"
# 后10位 "KLMNOPQRST" → "TONRKPLSQM"（按相同规则置换）
```

## 🔗 作为 Claude Code Skill 使用

本项目是一个 Claude Code Skill，当用户在对话中提到以下关键词时会被触发：

- `yian encryption`
- `yian加密`
- `yian cipher`

触发后，Claude Code 会自动调用 `scripts/encrypt.py` 执行加密或解密操作，并将 JSON 结果解析后反馈给用户。

## ⚠️ 注意事项

1. **非安全加密** — Yian Cipher 是一种简单的置换密码，置换模式固定且分组仅 10 字符，不具备密码学安全性，请勿用于保护敏感数据
2. **尾部明文** — 不足 10 个字符的尾部分组不会被加密，会以明文形式保留在输出中
3. **字符计数** — 中文、英文、数字、符号均以单个字符为单位计数，而非字节
4. **编码兼容** — 脚本内部强制使用 UTF-8 编码，确保跨平台一致性

## 📜 License

MIT
