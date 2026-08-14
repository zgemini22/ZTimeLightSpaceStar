"""Site structure: the numbered outline that drives navigation and routing.

Every page in the site is declared here exactly once. `build.py` walks this
tree to emit files, the sidebar, breadcrumbs, and prev/next links, so the
outline in the browser can never drift from the outline in the source.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Node:
    """One page. `slug` is the last URL segment; the full path is derived."""

    slug: str
    en: str
    zh: str
    #: Content key -> looked up in content/. Defaults to the derived path.
    key: Optional[str] = None
    children: list["Node"] = field(default_factory=list)
    #: Optional custom template name (see build.py).
    template: str = "page"

    # Filled in by `link()`.
    path: str = ""
    number: str = ""
    parent: Optional["Node"] = None
    depth: int = 0

    @property
    def url(self) -> str:
        return "/" + self.path if self.path else "/"

    @property
    def content_key(self) -> str:
        return self.key or (self.path.rstrip("/") or "home")

    def title(self, lang: str) -> str:
        return self.en if lang == "en" else self.zh


TREE = [
    Node(
        "happy", "How to Be Happy", "如何快乐",
        children=[
            Node(
                "cooking", "Cooking", "烹饪",
                children=[
                    Node("scripted-murder", "Fiction · Scripted Murder",
                         "虚构 · 剧本杀", template="archive"),
                ],
            ),
            Node("cbt", "CBT", "认知行为疗法"),
            Node("dating", "Dating", "恋爱"),
            Node(
                "classical-music", "Classical Music", "古典音乐",
                children=[
                    Node("beethoven", "Beethoven", "贝多芬"),
                    Node("debussy", "Debussy", "德彪西"),
                    Node("mozart", "Mozart", "莫扎特"),
                ],
            ),
        ],
    ),
    Node(
        "learn", "Learn", "学习",
        children=[
            Node("physics", "Physics · Relativity", "物理 · 相对论"),
            Node("computer-fundamentals", "Computer Fundamentals", "计算机基础"),
            Node("ai", "AI", "人工智能"),
            Node(
                "psychology", "Psychology", "心理学",
                children=[
                    Node(
                        "three-column-notebook",
                        "Three-Column Notebook App", "三栏笔记本 App",
                        template="app",
                        children=[
                            Node("download", "Download", "下载", template="download"),
                            Node("license", "License", "许可协议", template="license"),
                        ],
                    ),
                ],
            ),
            Node("personal-care", "Personal Care", "个人护理"),
        ],
    ),
    Node(
        "outlook", "Outlook", "观念",
        children=[
            Node("nonviolent-communication", "Nonviolent Communication", "非暴力沟通"),
            Node("intimate-relationships", "Intimate Relationships", "亲密关系"),
            Node("interpersonal-communication", "Interpersonal Communication", "人际沟通"),
        ],
    ),
    Node(
        "work", "Work", "工作",
        children=[
            Node(
                "ai", "AI", "人工智能", key="work/ai",
                children=[
                    Node("chatgpt", "ChatGPT — first use, 2023.02",
                         "ChatGPT — 初次使用，2023.02"),
                    Node("claude", "Claude — first use, 2026.05",
                         "Claude — 初次使用，2026.05"),
                    Node("gemini", "Gemini — first use, 2025.06",
                         "Gemini — 初次使用，2025.06"),
                ],
            ),
        ],
    ),
    Node("about", "About", "关于"),
]

HOME = Node("", "ZTimeLightSpace", "ZTimeLightSpace", key="home", template="home")


def link(nodes=TREE, parent=None, prefix="", numbers=True):
    """Populate path / number / parent / depth across the tree."""
    for i, node in enumerate(nodes, start=1):
        node.parent = parent
        node.depth = 0 if parent is None else parent.depth + 1
        node.path = f"{parent.path}{node.slug}/" if parent else f"{node.slug}/"
        node.number = f"{prefix}{i}" if numbers else ""
        link(node.children, node, f"{node.number}.", numbers)
    return nodes


def flatten(nodes=TREE):
    for node in nodes:
        yield node
        yield from flatten(node.children)


link()
HOME.path = ""
ALL_PAGES = [HOME] + list(flatten())
BY_KEY = {p.content_key: p for p in ALL_PAGES}

#: The Android app links to this exact URL from its About page, so the license
#: is published at that legacy path as well as under Learn -> Psychology.
LEGACY_LICENSE_PATH = "psychology/cbt/three-column-notebook/license/"
