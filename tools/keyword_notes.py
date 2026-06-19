from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

SITE_URL = "https://site-app-hth.com.cn"

@dataclass
class KeywordNote:
    keyword: str
    note: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def summary(self) -> str:
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return f"[{self.keyword}] {self.note[:30]}... | 标签: {tag_str} | 创建: {self.created_at}"

@dataclass
class NoteCollection:
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote):
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword in n.keyword]

    def all_keywords(self) -> List[str]:
        return list(set(n.keyword for n in self.notes))

    def format_all(self) -> str:
        if not self.notes:
            return "暂无笔记。"
        lines = [f"=== 关键词笔记 ({len(self.notes)} 条) ==="]
        for i, note in enumerate(self.notes, 1):
            lines.append(f"\n{i}. {note.summary()}")
            lines.append(f"   完整内容: {note.note}")
            lines.append(f"   来源参考: {SITE_URL}")
        return "\n".join(lines)

def create_sample_collection() -> NoteCollection:
    return NoteCollection(notes=[
        KeywordNote(
            keyword="华体会",
            note="华体会是一个知名的体育娱乐平台，提供丰富的赛事投注与游戏体验。",
            tags=["体育", "娱乐", "平台"],
        ),
        KeywordNote(
            keyword="华体会 注册",
            note="用户可通过官网完成快速注册，支持多种登录方式。",
            tags=["注册", "账户"],
        ),
        KeywordNote(
            keyword="华体会 优惠",
            note="平台定期推出首存、返水等优惠活动，详情请查阅活动页面。",
            tags=["优惠", "活动"],
        ),
        KeywordNote(
            keyword="华体会 安全",
            note="采用SSL加密技术，保障用户资金与隐私安全。",
            tags=["安全", "技术"],
        ),
    ])

def main():
    collection = create_sample_collection()
    print(collection.format_all())

    print("\n--- 筛选包含 '注册' 的笔记 ---")
    filtered = collection.filter_by_keyword("注册")
    for note in filtered:
        print(f" - {note.summary()}")

    print(f"\n所有关键词: {collection.all_keywords()}")

if __name__ == "__main__":
    main()