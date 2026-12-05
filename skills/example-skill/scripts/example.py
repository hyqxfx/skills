#!/usr/bin/env python3
"""示例脚本：演示 Skill 中 scripts/ 目录的用途。

实际项目中，将确定性、可复用的逻辑写在这里，由 SKILL.md 指明调用方式，
避免 AI 每次重新生成相同代码。
"""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Example skill script")
    parser.add_argument("--name", default="World", help="Name to greet")
    args = parser.parse_args()
    print(f"Hello, {args.name}! This is example-skill.")


if __name__ == "__main__":
    main()
