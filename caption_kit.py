#!/usr/bin/env python3
"""Generate copy-ready Instagram captions for Telugu kids-story reels.

Small, dependency-free helper for creators who publish part-wise
Telugu story reels: give it a title, part number and a one-line hook,
and it prints a caption, a pinned-comment question and hashtags.
"""

import argparse
import re

DEFAULT_HASHTAGS = [
    "TeluguStories",
    "KidsStories",
    "TeluguReels",
    "AIStory",
    "CuteBaby",
]


def slug_tag(text: str) -> str:
    """Turn a title into a CamelCase hashtag body."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "".join(word[:1].upper() + word[1:] for word in words)


def build_caption(title: str, part: int, hook: str, extra_tags=None) -> str:
    tags = [slug_tag(title), f"Part{part}"] + DEFAULT_HASHTAGS
    for tag in extra_tags or []:
        cleaned = slug_tag(tag)
        if cleaned and cleaned not in tags:
            tags.append(cleaned)
    hashtags = " ".join(f"#{tag}" for tag in tags if tag)
    return (
        f"{hook}\n\n"
        f"{title} | PART {part}\n\n"
        f"Next part kosam follow cheyandi! ❤️\n\n"
        f"{hashtags}"
    )


def build_pinned_comment(question: str) -> str:
    return f"{question} 👇 Mee guess comment cheyandi — next part lo telustundi!"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", required=True, help="Series title")
    parser.add_argument("--part", required=True, type=int, help="Part number")
    parser.add_argument("--hook", required=True, help="One-line hook for this part")
    parser.add_argument("--question", default="Next part lo em jarugutundi?")
    parser.add_argument("--tag", action="append", default=[], help="Extra hashtag")
    args = parser.parse_args()

    print(build_caption(args.title, args.part, args.hook, args.tag))
    print("\n--- Pinned comment ---")
    print(build_pinned_comment(args.question))


if __name__ == "__main__":
    main()
