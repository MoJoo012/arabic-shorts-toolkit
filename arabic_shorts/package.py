"""Generate a YouTube Shorts publishing package (title/description/hashtags/tags)."""
from __future__ import annotations
from dataclasses import dataclass, field

CATEGORIES = {
    "hacks": {
        "ar": ["حيل_مفيدة", "حيل_منزلية", "اختراعات", "أفكار_ذكية", "نصائح", "معلومات"],
        "en": ["lifehacks", "hacks", "diy", "tips"],
        "tags": ["حيل مفيدة", "حيل منزلية", "life hacks", "diy hacks", "home hacks"],
    },
    "comedy": {
        "ar": ["كوميديا", "ضحك", "كوميديا_عربية", "مواقف_مضحكة"],
        "en": ["funny", "comedy", "relatable", "memes"],
        "tags": ["كوميديا عربية", "فيديو مضحك", "funny arabic", "relatable comedy"],
    },
    "kids": {
        "ar": ["كرتون_أطفال", "قصص_أطفال", "قطة", "كلب", "قيم_إسلامية"],
        "en": ["kidscartoon", "cat", "dog", "moralstories"],
        "tags": ["كرتون أطفال", "قصص أطفال", "kids cartoon", "moral stories for kids"],
    },
    "football": {
        "ar": ["كرة_قدم", "ملخص_مباراة", "أهداف", "الدوري_الإنجليزي"],
        "en": ["football", "soccer", "goals", "premierleague"],
        "tags": ["كرة قدم", "ملخص مباراة", "football", "soccer goals"],
    },
    "islamic": {
        "ar": ["قرآن_كريم", "تلاوة_خاشعة", "راحة_نفسية", "طمأنينة", "جبر_الخواطر"],
        "en": ["quran", "quran_recitation"],
        "tags": ["قرآن كريم", "تلاوة خاشعة", "quran", "surah"],
    },
    "general": {"ar": ["معلومات", "فيديو_مفيد"], "en": ["viral", "trending"], "tags": ["معلومات", "shorts"]},
}
REGIONS = {
    "egypt": ["مصر", "egypt", "ترند_مصر", "اكسبلور"],
    "arab": ["اكسبلور", "ترند", "السعودية", "الإمارات", "المغرب", "الجزائر"],
    "world": ["fyp", "viral", "trending", "shorts"],
}

@dataclass
class Package:
    title: str
    description: str
    hashtags: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    pinned_comment: str = ""

    def to_markdown(self) -> str:
        return (
            f"# {self.title}\n\n## Description\n{self.description}\n\n"
            f"{' '.join('#' + h for h in self.hashtags)}\n\n"
            f"## Tags\n{', '.join(self.tags)}\n\n"
            f"## Pinned comment\n{self.pinned_comment}\n"
        )

def make_package(topic: str, category: str = "general", regions=("egypt", "arab", "world"),
                 hook: str = "", question: str = "", max_hashtags: int = 15) -> Package:
    """Build a package. Hashtags stay relevant (no unrelated stuffing)."""
    if not topic.strip():
        raise ValueError("topic is required")
    cat = CATEGORIES.get(category, CATEGORIES["general"])
    title = topic.strip()
    if "#shorts" not in title.lower():
        title = f"{title} #shorts"
    hashtags: list[str] = ["shorts"]
    for h in cat["ar"] + cat["en"]:
        if h not in hashtags:
            hashtags.append(h)
    for r in regions:
        for h in REGIONS.get(r, []):
            if h not in hashtags:
                hashtags.append(h)
    hashtags = hashtags[:max_hashtags]
    q = question or "ما رأيك؟ اكتب في التعليقات 👇"
    description = "\n".join(x for x in [hook, topic.strip(), q, "شارك الفيديو مع من يستفيد منه."] if x)
    return Package(title=title, description=description, hashtags=hashtags,
                   tags=list(cat["tags"]), pinned_comment=q)
