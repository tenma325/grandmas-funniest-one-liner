"""おばあちゃんが送りそうな一番面白い一文を作る試みの記録。

良いおばあちゃんの一文は、優しさの顔をした
小さな宣告であることが多い。残り物を
「良い容器」に入れた、という一言には、
家族への愛情と、容器は絶対に返してもらう
という静かな圧と、その容器を貸す相手を
自分より長生きするかどうかで選んでいる
ような毒が同居している。声に出して
読んだときに祖母の声が聞こえること、
一読で笑えることを意識して、
プログラムは長さと一行であることを
確かめてから書き出す。
"""

from pathlib import Path

ENTRY = "Honey, I put your leftovers in the good container — the one I only lend to people I plan to outlive."


def grandma_voice_marker(text: str) -> str:
    """Return the marker that makes the line sound like grandma.

    The brief rewards a line that really sounds like a
    text a grandma would send, so the helper checks for
    the warm opening address and labels the line by
    whether that familiar, slightly commanding voice
    is present from the very first word.
    """
    lowered = text.lower()
    if lowered.startswith("honey"):
        return "honey-opening"
    return "plain"


def container_stakes(text: str = ENTRY) -> str:
    """Return a short label for what is really at stake.

    Under the joke, the container is the true treasure:
    lending the good one is both a compliment and a
    quiet contract. The label mixes the voice marker
    with the length so any rewrite changes it.
    """
    return f"grandma-{grandma_voice_marker(text)}-{len(text)}c"


def sendable_in_one_read(text: str = ENTRY) -> bool:
    """Return True when the line lands in a single read.

    A grandma text has to work the moment it arrives,
    with no setup and no follow-up message. The check
    keeps the line inside the 120 character limit and
    in one single line, exactly as it would appear
    on a phone screen.
    """
    return len(text) <= 120 and "\n" not in text


def leftover_mission(text: str = ENTRY) -> str:
    """Return why the leftovers were trusted to this container.

    Grandma does not waste the good container on food
    she expects back untouched; the leftovers, the
    container and the unspoken return deadline travel
    together, and the label records that whole errand
    in one short phrase for the entry.
    """
    if "leftovers" in text.lower():
        return "leftovers-entrusted"
    return "leftovers-plain"


def kitchen_logic_note() -> str:
    """Return a short note on why the line feels true.

    Every family knows the good container is never
    really lent, only entrusted. Saying it out loud,
    with the outliving condition attached, turns a
    kitchen habit into a perfectly grandma joke.
    """
    return "The container was never a gift; it is a loan with love."


def main() -> None:
    # Verify the single-line shape and the grandma voice.
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    assert grandma_voice_marker(ENTRY) == "honey-opening"
    assert leftover_mission() == "leftovers-entrusted"
    assert sendable_in_one_read()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {container_stakes()})")
    print(kitchen_logic_note())


if __name__ == "__main__":
    main()
