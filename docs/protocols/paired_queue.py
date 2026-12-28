"""Minimal, deterministic queue model. No firmware inputs or hardware operations."""
from dataclasses import dataclass, field


@dataclass
class Queue:
    policy: str
    slots: list = field(default_factory=list)
    timer: int = 0
    sends: list = field(default_factory=list)
    unsent_reply: int = 0
    unsent_clear: int = 0
    wrong_sent_reply: int = 0

    def scan(self, tag):
        if tag:
            if not self.slots:
                self.timer = 1
            self.slots.append([tag, 0])

    def poll(self):
        if self.slots and self.timer == 1:
            self.sends.append(self.slots[0][0])
            self.slots[0][1] += 1
            self.timer = 751

    def reply(self, scripted_source):
        # Only the test oracle knows the source. A real ACK is untagged.
        if not self.slots:
            return
        head, sent = self.slots[0]
        if self.policy != "baseline" and not sent:
            return
        self.slots.pop(0)
        self.unsent_reply += int(sent == 0)
        self.wrong_sent_reply += int(bool(sent) and head != scripted_source)
        if not self.slots:
            self.timer = 0
        elif self.policy == "eager" or (self.policy == "guarded" and sent == 1):
            self.timer = 1

    def replace(self):
        self.unsent_clear += sum(n == 0 for _, n in self.slots)
        self.slots.clear()
        self.timer = 0


def paired(policy, repeat, hidden):
    q = Queue(policy)
    q.scan("A")
    q.poll()
    q.scan("B" if hidden else None)
    q.poll()
    if repeat:
        q.timer -= 750
        q.poll()
    for _ in range(1 + int(repeat)):
        q.reply("A")
        q.poll()
    q.replace()
    q.poll()
    assert not q.slots and not q.timer
    return "".join(q.sends), q.unsent_reply, q.unsent_clear, q.wrong_sent_reply


def verify():
    expected = {
        "baseline": [("A", 0, 1, 0), ("AA", 1, 0, 0)],
        "eager": [("AB", 0, 0, 0), ("AAB", 0, 0, 1)],
        "guarded": [("AB", 0, 0, 0), ("AA", 0, 1, 0)],
    }
    for policy, outcomes in expected.items():
        for repeat in (False, True):
            absent = paired(policy, repeat, False)
            present = paired(policy, repeat, True)
            assert absent == ("AA" if repeat else "A", 0, 0, 0)
            assert present == outcomes[int(repeat)]
            print(policy, "repeat" if repeat else "replacement", absent, present)

    # Even the guarded policy cannot authenticate a very late reply.
    q = Queue("guarded")
    q.scan("A")
    q.poll()
    q.scan("B")
    q.timer -= 750
    q.poll()
    q.reply("A")
    q.timer -= 750
    q.poll()
    q.reply("A")
    assert q.sends == ["A", "A", "B"] and q.wrong_sent_reply == 1
    print("late reply after successor TX remains ambiguous")

    # Replacement before the next poll wins. No sending cleared work.
    for policy in expected:
        q = Queue(policy)
        q.scan("A")
        q.poll()
        q.scan("B")
        q.reply("A")
        q.replace()
        q.poll()
        assert q.sends == ["A"] and q.unsent_clear == 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    verify()
