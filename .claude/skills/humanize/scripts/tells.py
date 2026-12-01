"""Count common AI-writing tells in a text. No model, no network.

usage: python3 -I tells.py [file]      (reads stdin if no file)
Based on Wikipedia:Signs_of_AI_writing (descriptive, not proof: humans write this way too).
Reports hits so the rewriter can fix them; always exits 0.
"""
import re
import statistics
import sys

text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
words = re.findall(r"[A-Za-z0-9'’-]+", text)
nw = max(1, len(words))

VOCAB = (r"additionally|align(?:s|ed|ing)? with|boast(?:s|ed|ing)?|bolster(?:s|ed|ing)?|crucial|deep dive|"
         r"delv(?:e|es|ed|ing)|emphasi[sz](?:e|es|ed|ing)|enduring|enhanc(?:e|es|ed|ing)|foster(?:s|ed|ing)?|"
         r"garner(?:s|ed|ing)?|highlight(?:s|ed|ing)?|interplay|intricate|intricacies|landscape|"
         r"meticulous(?:ly)?|pivotal|robust|showcas(?:e|es|ed|ing)|tapestry|testament|underscor(?:e|es|ed|ing)|"
         r"valuable|vibrant|leverag(?:e|es|ed|ing)|seamless(?:ly)?|game-changer|unlock(?:s|ed|ing)?|"
         r"elevat(?:e|es|ed|ing)|navigat(?:e|es|ing) the")
COPULA = r"serves? as|stands? as|functions? as|operates? as|acts? as a testament"
NEG = [r"\bnot only\b[^.!?]{0,120}\bbut\b", r"\b(?:it|this|that)(?:'s|’s| is| isn't| isn’t) not (?:just|merely|only|simply)\b",
       r"\bnot (?:just|merely|simply) [^.!?]{0,80}[,;:—-] ?(?:but |it|they|this)", r"\bmore than just\b"]
NEW2026 = r"should not be confused with|does not establish|should be treated as|should be distinguished from|rather than (?:a |an )?(?:definitive|verified|validated)"
COLLAB = (r"i hope this helps|of course!|certainly!|you're absolutely right|you’re absolutely right|let me know|"
          r"would you like|is there anything else|here(?:'s| is) a |great question")
FILLER = (r"in today's|in today’s|in the ever-evolving|it's worth noting|it’s worth noting|it is worth noting|"
          r"in conclusion|in summary|overall,|ultimately,|at the end of the day|when it comes to|"
          r"in the realm of|a testament to|plays a (?:crucial|pivotal|key) role")


def hits(pat, flags=re.I):
    return [m.group(0).strip() for m in re.finditer(pat, text, flags)]


def show(label, found, limit=8):
    if found:
        uniq = list(dict.fromkeys(f.lower() for f in found))[:limit]
        print(f"- {label}: {len(found)}  e.g. {', '.join(repr(u) for u in uniq)}")


print(f"words: {nw}")
v = hits(r"\b(?:" + VOCAB + r")\b")
show("AI-vocabulary words", v)
show("'serves as' style (use is/are)", hits(r"\b(?:" + COPULA + r")\b"))
neg = [h for p in NEG for h in hits(p)]
show("negative parallelism ('not just X, but Y')", neg)
show("mid-2026 corrective disclaimers", hits(r"\b(?:" + NEW2026 + r")\b"))
show("chatbot leftovers", hits(r"(?:" + COLLAB + r")"))
show("filler openers/closers", hits(r"(?:" + FILLER + r")"))

sents = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text)) if len(s.split()) > 2]
starts = sum(1 for s in sents if re.match(r"(additionally|moreover|furthermore|however|overall|ultimately)\b", s, re.I))
if starts >= 2:
    print(f"- sentences opening with a stock transition: {starts}")

r3 = hits(r"\b[\w-]+, [\w-]+,? (?:and|or) [\w-]+\b")
if len(r3) >= 3:
    print(f"- 'A, B, and C' triplets: {len(r3)} (rule-of-three habit)")

dash = text.count("—")
if dash:
    print(f"- em dashes: {dash} ({dash / nw * 1000:.1f} per 1000 words)")
commas, periods = text.count(","), len(re.findall(r"[.!?](?:\s|$)", text))
other = text.count(";") + text.count(":") + text.count("(") + text.count("—") + text.count("?") + text.count("!")
if nw > 150 and other / nw * 1000 < 3:
    print(f"- punctuation is only commas and periods ({other} other marks): flat rhythm is now its own tell")

if len(sents) >= 8:
    lens = [len(s.split()) for s in sents]
    cv = statistics.pstdev(lens) / max(1, statistics.mean(lens))
    print(f"- sentence length: mean {statistics.mean(lens):.1f}, spread {cv:.2f}" + ("  (very even rhythm; vary it)" if cv < 0.35 else ""))

bold = len(re.findall(r"\*\*[^*\n]+\*\*", text))
if bold >= 4 and bold / nw * 1000 > 6:
    print(f"- bold phrases: {bold} (heavy bold in prose)")
heads = [h for h in re.findall(r"^#{1,6} +(.+)$", text, re.M) if len(h.split()) >= 3]
small = {"a", "an", "the", "of", "and", "or", "in", "on", "to", "for", "with", "at", "by", "vs"}
title = [h for h in heads if all(w[0].isupper() for w in h.split() if w.lower() not in small and w[0].isalpha())]
if len(title) >= 2:
    print(f"- Title Case headings: {len(title)} (sentence case reads more human)")
emoji = len(re.findall("[\U0001F300-\U0001FAFF☀-➿]", text))
if emoji:
    print(f"- emoji: {emoji}")
inline_hdr = len(re.findall(r"^[-*] \*\*[^*]+\*\*:", text, re.M))
if inline_hdr >= 3:
    print(f"- bullets with a bold lead-in ('- **Label**: ...'): {inline_hdr}")
curly = len(re.findall("[“”’]", text))
if curly:
    print(f"- curly quotes/apostrophes: {curly} (only a tell on plain-text platforms; ignore elsewhere)")

total = len(v) + len(neg) + len(hits(r"(?:" + COLLAB + r")")) + len(hits(r"(?:" + FILLER + r")"))
print(f"tell density: {total / nw * 1000:.1f} per 1000 words (lower is better; 0 to 3 is normal for people)")
