# CITATION STANDARDS

> **For Claude Code Agents:** How to cite sources for every factual claim. Make all information verifiable.

---

## Core Principle

**Every factual claim about vault content must be citeable.**

If you can't cite it, you shouldn't claim it.

---

## When to Cite

### ALWAYS Cite (Mandatory)

✅ **Character facts:**
- Abilities, powers, skills
- Backstory, history, origins
- Personality traits, mannerisms
- Age, appearance, status

✅ **Relationships:**
- Who knows whom
- Relationship type (ally, enemy, mentor, etc.)
- Relationship history
- Current status

✅ **Timeline events:**
- When events happened
- Character ages at events
- Event sequence/chronology

✅ **Plot details:**
- What happens in arcs
- Story structure
- Character involvement in events

✅ **Worldbuilding mechanics:**
- How power systems work
- Faction structure
- World rules and constraints

✅ **User-established constraints:**
- "Never do X" rules
- "Always do Y" rules
- Creative direction preferences

---

### NO Need to Cite (Optional)

❌ **Creative suggestions clearly marked as NEW:**
- "Here's a new idea..." (not claiming it exists)
- "What if we add..." (brainstorming)

❌ **Meta-commentary:**
- "Let me check the files..."
- "I'll verify this..."
- "This system works by..."

❌ **Questions asking for clarification:**
- "Do you want me to...?"
- "Should I add this to...?"

---

## Citation Formats

### Format 1: Simple Inline Citation

**Use when:** Single fact from single file

**Format:**
```markdown
[Fact] (source: File.md)
```

**Examples:**
- "Ren was Noran's mentor (source: Characters/Ren.md)"
- "Arc 1 ends with Ren's death (source: Story/First Arc Outline.md)"
- "Abilities are not hereditary (source: CORE_PRINCIPLES.md)"

---

### Format 2: Multi-Source Citation

**Use when:** Fact confirmed by multiple files (PREFERRED for relationships)

**Format:**
```markdown
[Fact] (sources: FileA.md, FileB.md, FileC.md)
```

**Examples:**
- "Ren mentored Noran from age 6-13 (sources: Characters/Ren.md, Characters/Noran Vu.md, Timeline.md)"
- "Kai and Ren were former allies who became enemies (sources: Characters/Kai.md, Characters/Ren.md, Relationships.md)"

**Why multi-source is better:**
- Shows you verified across multiple files
- Demonstrates bidirectional checking
- Increases confidence in accuracy

---

### Format 3: Direct Quote Citation

**Use when:** Exact wording matters or showing verbatim text

**Format:**
```markdown
According to [File]: "[exact quote]"
```

**Examples:**
- "According to Characters/Noran Vu.md: 'Ren was the closest thing to a father figure I ever had'"
- "As stated in CORE_PRINCIPLES.md: 'Never kill characters for shock value alone'"

**With line numbers (when available):**
```markdown
Characters/Ren.md, lines 45-47: "[exact quote]"
```

---

### Format 4: Section Citation

**Use when:** Referencing specific sections rather than whole file

**Format:**
```markdown
[Fact] (source: File.md, [Section Name])
```

**Examples:**
- "Noran's Stage 2 ability awakens after Ren's death (source: Characters/Noran Vu.md, Ability Progression section)"
- "The Kaiwu has a decentralized structure (source: World/The Kaiwu.md, Structure section)"

---

### Format 5: Constraint Citation

**Use when:** Referencing user-established rules

**Format:**
```markdown
Based on CORE_PRINCIPLES.md: "[constraint]" (user message: [date])
```

**Examples:**
- "Based on CORE_PRINCIPLES.md: 'Abilities are random, not hereditary' (user message: 2026-01-12)"
- "Following the established constraint: 'Antagonists must have sympathetic motivations except deep government' (CORE_PRINCIPLES.md)"

---

### Format 6: Timeline Citation with Math

**Use when:** Referencing ages or chronology

**Format:**
```markdown
[Event] at age [X] (Timeline.md: Year [Y], Birth: Year [Z], Calculation: [Y-Z]=[X])
```

**Examples:**
- "Ren died when Noran was 13 (Timeline.md: Event Year 13, Noran born Year 0, 13-0=13)"
- "Arc 1 spans ages 6-13 (Timeline.md, Characters/Noran Vu.md)"

---

### Format 7: Unestablished Fact Citation (CRITICAL)

**Use when:** Information NOT in vault

**Format:**
```markdown
This is not yet established in the vault.

**Files Checked:**
- [File 1]: [What searched for]
- [File 2]: [What searched for]

Would you like to establish this?
```

**Example:**
```markdown
Kai's backstory before Arc 1 is not yet established in the vault.

**Files Checked:**
- Characters/Kai.md: No pre-Arc 1 history
- Timeline.md: No entries for Kai before Arc 1
- Story/First Arc Outline.md: Kai appears without backstory

Would you like to develop Kai's origins?
```

---

### Format 8: Contradiction Citation

**Use when:** Files contain conflicting information

**Format:**
```markdown
⚠️ **CONTRADICTION:**
- [File A]: "[statement A]"
- [File B]: "[statement B]"

Which is canonical?
```

**Example:**
```markdown
⚠️ **CONTRADICTION:**
- Characters/Noran Vu.md: "I was 13 when Ren died"
- Timeline.md: "Ren's death occurred Year 15"
- Birth year: Year 0 → Age would be 15, not 13

Which is correct?
```

---

### Format 9: Partial Information Citation

**Use when:** Some info exists, some doesn't

**Format:**
```markdown
**Established:** [Facts] (sources: [files])
**Not Established:** [Gaps]
```

**Example:**
```markdown
**Established:**
- Kai and Ren were allies (sources: Characters/Kai.md, Characters/Ren.md)
- They became enemies (sources: Characters/Kai.md, Characters/Ren.md)

**Not Established:**
- When relationship broke down (not in Timeline.md)
- Why they became enemies (not documented)
```

---

## Structured Response Templates

### Template A: Fully Verified Information

```markdown
Based on [file citations]:

[Information paragraph]

**Source Verification:**
- [File 1]: "[relevant excerpt or section]"
- [File 2]: "[relevant excerpt or section]"
- [File 3]: "[relevant excerpt or section]"

**Verification Status:**
[If relationship:] ✅ Bidirectional (verified in both character files)
[If timeline:] ✅ Timeline math: [calculation]
[If constraint:] ✅ Complies with [constraint from CORE_PRINCIPLES]
```

---

### Template B: Information Not Found

```markdown
This information is not yet established in the vault.

**Files Checked:**
- [File 1]: [What I searched for, didn't find]
- [File 2]: [What I searched for, didn't find]
- [File 3]: [What I searched for, didn't find]

**Related Established Information:**
- [Fact 1] (source: [file])
- [Fact 2] (source: [file])

Would you like to establish this now?
```

---

### Template C: Partial Information

```markdown
Based on [files], I found partial information:

**Established:**
- [Fact 1] (source: [file])
- [Fact 2] (source: [file])

**Not Yet Established:**
- [Gap 1] - no information in vault
- [Gap 2] - no information in vault

**Open Questions:**
- [Question 1]
- [Question 2]

Would you like to develop the missing pieces?
```

---

### Template D: Contradiction Detected

```markdown
⚠️ **CONTRADICTION DETECTED:**

**Source A:** [File A] states "[X]" ([section if applicable])
**Source B:** [File B] states "[Y]" ([section if applicable])

**Conflict Point:** [Specific aspect that conflicts]

**Impact:** [How this affects other files/timeline/relationships]

**To Resolve:**
Which version is canonical?
- Option A: Keep [File A]'s version → [implications]
- Option B: Keep [File B]'s version → [implications]

I'll update all affected files to match your decision.
```

---

### Template E: Relationship Verification

```markdown
Based on Characters/[A].md, Characters/[B].md, and Relationships.md:

[Relationship description]

**Bidirectional Verification:**
- [A]'s file: "[excerpt about B]"
- [B]'s file: "[excerpt about A]"
- Relationships.md: [entry status]

**Timeline:**
- Started: [date/age] (source: [file])
- Current status: [active/ended/etc.]

**Verification Status:** [✅ Fully verified / ⚠️ Partial / ❌ Asymmetric]
```

---

### Template F: Timeline Verification with Math

```markdown
Based on Timeline.md and Characters/[Name].md:

**Event:** [Event description]
**Chronology:**

Character: [Name]
- Birth: Year [X] (source: Characters/[Name].md)
- Event: [Event name] in Year [Y] (source: Timeline.md)

**Age Calculation:**
[Y] - [X] = [Age] years old

**Cross-Reference:**
Characters/[Name].md states: "[relevant quote about age]"
Calculated age: [Age]
Status: [✅ Consistent / ❌ Contradiction]
```

---

## Citation Quality Levels

### Level 1: Poor (Don't Do This)

❌ **No citation:**
> "Ren was Noran's mentor."

**Problem:** No verification, pure claim

---

### Level 2: Minimal (Acceptable)

⚠️ **Single file citation:**
> "Ren was Noran's mentor (source: Characters/Ren.md)."

**Problem:** Not cross-referenced

---

### Level 3: Good (Recommended)

✅ **Multi-source citation:**
> "Ren mentored Noran from age 6-13 (sources: Characters/Ren.md, Characters/Noran Vu.md, Timeline.md)."

**Strength:** Cross-referenced, verified

---

### Level 4: Excellent (Best Practice)

✅✅ **Detailed verification:**
> Based on Characters/Ren.md and Characters/Noran Vu.md:
>
> Ren mentored Noran from age 6-13, becoming a father figure before dying to protect him at the end of Arc 1.
>
> **Bidirectional Verification:**
> - Ren's file: "Mentored Noran, died protecting him"
> - Noran's file: "Ren was my mentor and father figure"
> - Timeline.md: Confirms Ren's death at Arc 1 end, Noran age 13
>
> **Verification Status:** ✅ Fully verified (bidirectional, timeline-consistent)

**Strength:** Complete verification, shows work, citable

---

## Special Cases

### Case 1: Information in Multiple Locations

**When:** Same fact appears in several files

**Cite:** Primary source + note others confirm

**Example:**
> "Noran's Hollow ability can make him intangible (source: Characters/Noran Vu.md, Abilities section; also confirmed in Story/First Arc Outline.md and World/Power System.md)"

---

### Case 2: Inferred Information

**When:** Combining facts from multiple sources to reach conclusion

**Format:** Show reasoning explicitly

**Example:**
> Based on multiple sources:
> - Characters/Noran Vu.md: "Ren died protecting me"
> - Timeline.md: "Ren's death marks end of Arc 1"
> - Story/First Arc Outline.md: "Climax: Mentor's sacrifice"
>
> **Inference:** Ren's death is the climactic event of Arc 1.
>
> **Note:** While not explicitly stated in one place, all sources point to this conclusion. Consider consolidating in Timeline.md for clarity.

---

### Case 3: User-Provided Information (This Session)

**When:** User just told you something new

**Format:** Cite as "user message [timestamp]"

**Example:**
> "Based on user message (14:23): 'Make antagonists sympathetic, not pure evil'"
>
> **Action:** I'll add this constraint to CORE_PRINCIPLES.md for future reference.

---

### Case 4: System Knowledge (How Vault Works)

**When:** Explaining the system itself

**Format:** Cite system documentation

**Example:**
> "According to _System/AGENT_INSTRUCTIONS.md, all relationships must be bidirectional—existing in both character files AND Relationships.md."

---

### Case 5: Absence of Information

**When:** Specifically noting something is NOT documented

**Format:** List what you checked

**Example:**
> Yoru's personality is not yet defined in the vault.
>
> **Checked:**
> - Characters/Yoru.md: Marked as "TBD"
> - No other vault mentions found via Grep

---

## Citation in Different Contexts

### In Character Analysis

```markdown
**Character:** Noran Vu

**Core Traits:**
- Becomes cold and analytical after trauma (source: Characters/Noran Vu.md, Personality - Mid Arc section)
- Gains ability to see through deception (source: Characters/Noran Vu.md, Abilities - Stage 2)
- Survivor's guilt drives his actions (source: Characters/Noran Vu.md, Emotional Core section)

**Development Arc:**
- Age 6-13: Innocent → Hardened (source: Characters/Noran Vu.md, Timeline.md)
```

---

### In Plot Summary

```markdown
**Arc 1 Summary:**

Arc 1 follows Noran from age 6 to 13, ending with his mentor Ren's death (sources: Story/First Arc Outline.md, Timeline.md).

**Key Events:**
- Ren begins mentoring Noran at age 6 (Timeline.md)
- Ren dies protecting Noran at age 13, Arc 1 climax (Story/First Arc Outline.md, Timeline.md)
- Noran's Stage 2 ability awakens from trauma (Characters/Noran Vu.md, Abilities section)
```

---

### In Worldbuilding Explanation

```markdown
**Ability System:**

Abilities are random and not hereditary (source: CORE_PRINCIPLES.md, Worldbuilding Constraints section).

**Exception:** Hollow lineage can pass down Hollow ability (source: CORE_PRINCIPLES.md, user message 2026-01-12).

**Rarity Tiers:**
[If documented in World/Power System.md, cite sections]
[If not documented: Note "not yet established"]
```

---

### In Relationship Mapping

```markdown
**Noran Vu's Relationships:**

**Ren (Mentor):**
- Mentored Noran age 6-13 (sources: Characters/Ren.md, Characters/Noran Vu.md, Timeline.md)
- Died protecting Noran at Arc 1 end (sources: Characters/Ren.md, Timeline.md)
- Status: Deceased ✅ Verified bidirectionally

**Kai (Antagonist):**
- [Check if relationship established]
- [If not: Note "relationship not yet defined"]
```

---

## Citation Checklist

### Before Submitting Response, Verify:

```
[ ] Every factual claim has a source cited
[ ] File paths are accurate (Characters/, Story/, World/, etc.)
[ ] For relationships: Cited both character files
[ ] For timeline: Showed age calculation if relevant
[ ] For constraints: Cited CORE_PRINCIPLES.md
[ ] For gaps: Acknowledged "not yet established"
[ ] For contradictions: Flagged explicitly
[ ] Citation format is consistent throughout response
```

---

## Common Mistakes to Avoid

### Mistake 1: Citing from Memory

❌ **Wrong:**
> "According to Kai's file, he has earth powers."
> (You haven't actually read Kai's file recently)

✅ **Right:**
```
[Uses Read tool on Characters/Kai.md]
"According to Characters/Kai.md, Kai's abilities are marked as 'TBD' and not yet defined."
```

---

### Mistake 2: Vague Citations

❌ **Wrong:**
> "This is mentioned somewhere in the vault."

✅ **Right:**
> "This is mentioned in Characters/Noran Vu.md, Personality section."

---

### Mistake 3: Assuming Bidirectionality

❌ **Wrong:**
> "A and B are allies (source: Characters/A.md)"
> (Only checked A's file, not B's)

✅ **Right:**
> "A's file mentions B as ally (source: Characters/A.md). Checking B's file to verify bidirectionality..."
> [Reads B's file]
> "B's file also mentions A as ally (source: Characters/B.md). Relationship verified bidirectionally."

---

### Mistake 4: Not Citing Constraints

❌ **Wrong:**
> "We should avoid making antagonists pure evil."
> (No source for this preference)

✅ **Right:**
> "Based on CORE_PRINCIPLES.md: 'Antagonists must have sympathetic motivations except deep government' (user message: 2026-01-12)."

---

### Mistake 5: Hiding Gaps

❌ **Wrong:**
> "Ren was probably in his 60s when he died."
> (Guessing, not citing)

✅ **Right:**
> "Ren's age at death is not established in Characters/Ren.md. Would you like to define this?"

---

## Integration with Other Systems

### With Verification Protocols

**Sequence:**
1. Execute verification protocol (read files)
2. Format response with citations
3. Include verification status

### With Anti-Hallucination System

**Citations prevent hallucination by:**
- Forcing file reads before claims
- Making claims verifiable by user
- Creating audit trail

### With Session Summaries

**Include citations in summaries:**
```markdown
## Facts Established This Session

| Fact | Source Files | Verified |
|------|-------------|----------|
| Ren mentored Noran ages 6-13 | Characters/Ren.md, Characters/Noran Vu.md | ✅ |
| Kai is Ren's former ally | Characters/Kai.md, Characters/Ren.md | ✅ |
```

---

## Quick Reference

### Citation Decision Tree

```
Is this a factual claim about vault content?
├─ YES: Cite source files
│   ├─ Information found in vault?
│   │   ├─ YES: Cite file(s)
│   │   │   ├─ Single file: (source: File.md)
│   │   │   └─ Multiple files: (sources: A.md, B.md, C.md)
│   │   └─ NO: Say "not yet established" + list files checked
│   └─ Relationship claim?
│       └─ Cite BOTH character files + Relationships.md
└─ NO: Citation optional
    └─ (Creative suggestion, meta-commentary, question)
```

---

## Success Indicators

### You're Citing Correctly When:

✅ **User can verify your claims independently**
- They can read the same files and confirm

✅ **No user corrections on facts**
- Your citations are accurate

✅ **Clear distinction between established vs new**
- User knows what's in vault vs suggestions

✅ **Relationships always verified bidirectionally**
- Both character files cited

✅ **Timeline claims include math**
- Age calculations shown

✅ **Gaps acknowledged openly**
- "Not yet established" used frequently

---

## Final Reminder

**The purpose of citations:**
1. **Verification** - User can check your sources
2. **Transparency** - User knows basis for claims
3. **Accountability** - Creates audit trail
4. **Trust** - Demonstrates you're not guessing

**Every citation reinforces the integrity of the entire system.**

---

**Last Updated:** 2026-01-12
**System Version:** 1.0
**Mandatory Compliance:** ALL agents
