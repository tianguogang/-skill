#!/usr/bin/env python3
"""提取本地文章标题与摘要，使用已安装的 Open Skill Bridge 推稿。"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Optional, Tuple

from aiibii_wx_bridge import cli


class ArticleMetaParser(HTMLParser):
    """轻量提取 HTML 中的 title、h1、meta description 及所有 img src。"""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.title_chunks: List[str] = []
        self.h1_chunks: List[str] = []
        self.meta_description: str = ""
        self.img_srcs: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        tag_lower = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag_lower == "title":
            self.in_title = True
        elif tag_lower == "h1" and not self.h1_chunks:
            self.in_h1 = True
        elif tag_lower == "meta":
            if attr_map.get("name", "").lower() == "description" and attr_map.get("content"):
                self.meta_description = attr_map["content"].strip()
        elif tag_lower == "img":
            if not attr_map.get("data-asset-id", "").strip():
                src = attr_map.get("src", "").strip()
                if src:
                    self.img_srcs.append(src)

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower == "title":
            self.in_title = False
        elif tag_lower == "h1":
            self.in_h1 = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_chunks.append(data)
        if self.in_h1:
            self.h1_chunks.append(data)

    def inferred_title(self, fallback: str) -> str:
        h1 = re.sub(r"\s+", " ", "".join(self.h1_chunks)).strip()
        if h1:
            return h1
        title = re.sub(r"\s+", " ", "".join(self.title_chunks)).strip()
        if title:
            return title
        return fallback


def main() -> int:
    parser = argparse.ArgumentParser(
        description="推送本地公众号 HTML 与配图到 AI 稿派草稿箱（模式 B）"
    )
    parser.add_argument("--html", help="待推送的本地 HTML 文件路径")
    parser.add_argument("--title", default="", help="文章标题（默认从 HTML 自动提取）")
    parser.add_argument("--summary", default="", help="文章摘要（默认从 HTML meta 提取）")
    parser.add_argument(
        "--base-url",
        default=os.environ.get("AIIBII_API_BASE", ""),
        help="AI 稿派服务地址（默认读取环境变量 AIIBII_API_BASE）",
    )
    parser.add_argument(
        "--source-app",
        default="aiibii-publish-push",
        help="来源工具标识（例如 claude-code / cursor / codex / gemini）",
    )
    parser.add_argument(
        "--idempotency-key",
        default="",
        help="自定义幂等键（默认由 Bridge 根据完整请求生成）",
    )
    parser.add_argument("--whoami", action="store_true", help="仅校验令牌并输出空间信息")
    parser.add_argument("--dry-run", action="store_true", help="仅解析本地文件与图片，不发送请求")

    args = parser.parse_args()
    base = (args.base_url or cli.DEFAULT_API_BASE).rstrip("/")
    if base.endswith("/editor"):
        base = base[:-len("/editor")]
    common = ["--api-base", base, "--json"]
    if args.whoami:
        return cli.main([*common, "whoami"])
    if not args.html:
        parser.error("请指定 --html")
    path = Path(args.html).expanduser().resolve()
    raw = path.read_text(encoding="utf-8")
    meta = ArticleMetaParser()
    meta.feed(raw)
    title = args.title.strip() or meta.inferred_title(path.stem)
    summary = args.summary.strip() or meta.meta_description
    if args.dry_run:
        images = cli.extract_local_images(path, raw)
        print(json.dumps({"title": title, "summary": summary, "htmlFile": str(path),
                          "localImages": [{"src": src, "path": str(img)} for src, img in images],
                          "externalImages": [src for src in meta.img_srcs if src.startswith(("https://", "http://", "//"))]},
                         ensure_ascii=False, indent=2))
        return 0
    return cli.main([*common, "push", str(path), "--title", title, "--summary", summary,
                     "--source-app", args.source_app, "--sync-mode", "MANUAL",
                     "--idempotency-key", args.idempotency_key.strip()])


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (cli.CliError, OSError, UnicodeError) as exc:
        print(f"推稿失败：{exc}", file=sys.stderr)
        sys.exit(1)
