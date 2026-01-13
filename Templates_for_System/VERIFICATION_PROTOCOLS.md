# VERIFICATION PROTOCOLS

> **For Claude Code Agents:** Pre-flight checklists for common query types. Execute BEFORE responding to user queries.

---

## Protocol Selection Guide

**Match user query to appropriate protocol:**

| Query Type | Protocol | Example Questions |
|------------|----------|-------------------|
| Character Relationship | Protocol 1 | "What's X's relationship with Y?" |
| Character Backstory | Protocol 2 | "Tell me about X's past" |
| Plot/Story Events | Protocol 3 | "What happens in Arc N?" |
| Timeline/Chronology | Protocol 4 | "When did X happen?", "How old is X?" |
| Worldbuilding/Lore | Protocol 5 | "How does the power system work?" |
| Abilities/Powers | Protocol 6 | "What can X do?", "Can X use Y?" |

---

## Protocol 1: Character Relationship Verification

### Trigger
User asks about relationship between two characters

### Pre-flight Checklist

```
- [ ] Step 1: Find Character A's file
      Tool: Glob "Characters/*.md" | grep "Character A"

- [ ] Step 2: Find Character B's file
      Tool: Glob "Characters/*.md" | grep "Character B"

- [ ] Step 3: Read Character A's file
      Tool: Read "Characters/Character A.md"
      Action: Look for "Relationships" section

- [ ] Step 4: Read Character B's file
      Tool: Read "Characters/Character B.md"
      Action: Look for "Relationships" section

- [ ] Step 5: Read central relationship map
      Tool: Read "Relationships.md"
      Action: Search for A ↔ B entry

- [ ] Step 6: Verify bidirectionality
      Check: A's file mentions B?
      Check: B's file mentions A?
      Check: Relationships.md has entry?

- [ ] Step 7: Check standardized relationship terms
      Tool: Read "_System/CONTROLLED_VOCABULARIES.md"
      Action: Verify relationship uses standard terms (e.g., "enemy" not "opponent")

- [ ] Step 8: Check relationship type consistency
      Verify: Types are reciprocal (mentor ↔ mentee, ally ↔ ally, etc.)
      Verify: Using exact terms from CONTROLLED_VOCABULARIES.md

- [ ] Step 9: Check timeline
      Tool: Read "Timeline.md"
      Action: Find when relationship began/changed

- [ ] Step 10: Identify contradictions
      Compare: All sources match?
      Flag: Any inconsistencies
```

### Verification Status Codes

- ✅ **Fully Verified** - All sources match, bidirectional, timeline consistent
- ⚠️ **Partially Verified** - Mentioned in files but gaps exist (timeline unclear, etc.)
- ❌ **Asymmetric** - Only mentioned in one file, not bidirectional
- 🔄 **Contradictory** - Files conflict on relationship details
- ❓ **Unestablished** - Not found in any files

### Response Template

```markdown
Based on [Character A file], [Character B file], and Relationships.md:

[Relationship description]

**Source Verification:**
- Characters/A.md: "[exact excerpt]"
- Characters/B.md: "[exact excerpt]"
- Relationships.md: [entry status]
- Timeline.md: [when established]

**Verification Status:** [✅/⚠️/❌/🔄/❓]
```

### If Asymmetric or Unestablished

```markdown
⚠️ **Relationship verification incomplete:**

**Found in:**
- Character A's file: [what was mentioned]

**NOT found in:**
- Character B's file: [no mention]
- Relationships.md: [no entry]

This relationship is not fully established. Would you like to:
A) Add to Character B's file and Relationships.md
B) Remove from Character A's file (not canonical)
```

---

## Protocol 2: Character Backstory Verification

### Trigger
User asks about character's history, background, or past

### Pre-flight Checklist

```
- [ ] Step 1: Find character file
      Tool: Glob "Characters/*.md" | grep "Character Name"

- [ ] Step 2: Read character file
      Tool: Read "Characters/Character Name.md"
      Action: Read entire file, note what IS established

- [ ] Step 3: Search entire vault for mentions
      Tool: Grep "Character Name" --output_mode=content -C 3
      Action: Find all references to character

- [ ] Step 4: Check Timeline for character events
      Tool: Read "Timeline.md"
      Action: Find character's chronological events

- [ ] Step 5: Check story outlines for character appearances
      Tool: Glob "Story/*.md"
      Tool: Read relevant arc outlines
      Action: Find character's role in story

- [ ] Step 6: Identify established vs unestablished
      Document: What IS in vault
      Document: What ISN'T in vault

- [ ] Step 7: Check for contradictions
      Compare: Character file vs Timeline vs Story files
      Flag: Any inconsistencies
```

### Response Template

```markdown
Based on Characters/[Name].md and related files:

**Established Background:**
- [Fact 1] (source: [file])
- [Fact 2] (source: [file])
- [Fact 3] (source: [file])

**Timeline Events:**
- [Event] at age [X] (source: Timeline.md)

**Not Yet Established:**
- [Gap 1] - no information found
- [Gap 2] - no information found

**Verification Status:** [✅ Complete / ⚠️ Partial]
```

---

## Protocol 3: Plot/Story Event Verification

### Trigger
User asks about story events, arc details, or plot points

### Pre-flight Checklist

```
- [ ] Step 1: Identify relevant arc
      User mentioned: Arc [N]

- [ ] Step 2: Find arc outline file
      Tool: Glob "Story/*Arc*.md"

- [ ] Step 3: Read arc outline
      Tool: Read "Story/Arc N Outline.md"
      Action: Read entire file

- [ ] Step 4: Check Timeline for events
      Tool: Read "Timeline.md"
      Action: Find chronological placement

- [ ] Step 5: Check character files for involved characters
      Tool: Read "Characters/[Name].md" for each involved character
      Action: Verify character perspectives match plot

- [ ] Step 6: Check CORE_PRINCIPLES for narrative constraints
      Tool: Read "CORE_PRINCIPLES.md"
      Action: Verify no constraint violations

- [ ] Step 7: Check previous arcs for continuity
      Tool: Read previous arc outlines
      Action: Verify no contradictions with earlier events

- [ ] Step 8: Identify gaps or contradictions
      Document: What IS established
      Flag: Any inconsistencies
```

### Response Template

```markdown
Based on Story/Arc [N] Outline.md:

**Plot Summary:**
[Event summary]

**Key Events:**
- [Event 1] (source: Arc N Outline, Timeline.md)
- [Event 2] (source: Arc N Outline, Timeline.md)

**Character Involvement:**
- [Character A]: [role] (source: Characters/A.md)
- [Character B]: [role] (source: Characters/B.md)

**Narrative Constraints Checked:**
✅ [Constraint from CORE_PRINCIPLES]

**Verification Status:** [✅/⚠️]
```

---

## Protocol 4: Timeline/Chronology Verification

### Trigger
User asks "when", about ages, dates, or chronological order

### Pre-flight Checklist

```
- [ ] Step 1: Read Timeline file
      Tool: Read "Timeline.md"
      Action: Find relevant event

- [ ] Step 2: Read character files for birth dates
      Tool: Read "Characters/[Name].md"
      Action: Extract birth year or reference age

- [ ] Step 3: Calculate ages manually
      Formula: Age = Event Year - Birth Year
      Show work: [calculation]

- [ ] Step 4: Cross-reference with character file
      Compare: Calculated age vs stated age in character file

- [ ] Step 5: Cross-reference with story outlines
      Tool: Read relevant "Story/Arc*.md"
      Action: Verify event placement matches narrative

- [ ] Step 6: Check for contradictions
      Flag: Age calculations don't match
      Flag: Event order contradicts narrative
      Flag: Impossible timelines (mentor younger than mentee, etc.)

- [ ] Step 7: Verify math
      Double-check: All age calculations
```

### Age Calculation Template

```markdown
**Chronology Verification:**

**Character:** [Name]
- Birth: Year [X] (source: Characters/[Name].md)
- Event: [Event name] in Year [Y] (source: Timeline.md)
- Age at event: [Y] - [X] = [Age] ✅

**Cross-reference:**
- Character file states: "I was [age] when [event]"
- Calculated age: [age]
- Match: [✅ Consistent / ❌ Contradiction]
```

### If Contradiction Detected

```markdown
⚠️ **AGE CONTRADICTION DETECTED:**

**Source A:** Timeline.md states event occurred Year [Y]
**Source B:** Character file states "I was [age] when [event]"
**Birth year:** Year [X]

**Calculation:** [Y] - [X] = [calculated age]
**Stated age:** [stated age]
**Discrepancy:** [difference]

Which is canonical?
- Option A: Event was Year [Y] (character age should be [calculated])
- Option B: Character was age [stated] (event should be Year [X + stated])
```

---

## Protocol 5: Worldbuilding/Lore Verification

### Trigger
User asks about world mechanics, systems, factions, locations, or lore

### Pre-flight Checklist

```
- [ ] Step 1: Identify topic area
      Topic: [Power system / Faction / Location / etc.]

- [ ] Step 2: Find worldbuilding file
      Tool: Glob "World/*.md" | grep "[topic]"

- [ ] Step 3: Read worldbuilding file
      Tool: Read "World/[Topic].md"
      Action: Read entire file

- [ ] Step 4: Check CORE_PRINCIPLES for system rules
      Tool: Read "CORE_PRINCIPLES.md"
      Action: Find relevant constraints/rules

- [ ] Step 5: Check for user-established rules
      Look for: "User message: [date]" citations
      Note: Any exceptions or special cases

- [ ] Step 6: Grep for all mentions
      Tool: Grep "[topic]" --output_mode=content -C 3
      Action: Find all vault references

- [ ] Step 7: Check for contradictions
      Compare: Worldbuilding file vs CORE_PRINCIPLES vs character files
      Flag: Any inconsistencies

- [ ] Step 8: Identify documented vs undocumented
      Document: What IS established
      Document: What ISN'T established
```

### Response Template

```markdown
Based on World/[Topic].md and CORE_PRINCIPLES.md:

**System Mechanics:**
- [Rule 1] (source: World/[Topic].md)
- [Rule 2] (source: World/[Topic].md)

**Established Rules:**
- [Rule] (source: CORE_PRINCIPLES.md, user message [date])

**Exceptions:**
- [Exception] (source: [file], reason: [why])

**Not Yet Defined:**
- [Gap 1]
- [Gap 2]

**Verification Status:** [✅/⚠️]
```

---

## Protocol 6: Abilities/Powers Verification

### Trigger
User asks what a character can do, about their powers/abilities

### Pre-flight Checklist

```
- [ ] Step 1: Read character file
      Tool: Read "Characters/[Name].md"
      Action: Find "Abilities" or "Powers" section

- [ ] Step 2: Read power system file
      Tool: Read "World/Power-System.md" (if exists)
      Action: Understand system mechanics

- [ ] Step 3: Check CORE_PRINCIPLES for ability rules
      Tool: Read "CORE_PRINCIPLES.md"
      Action: Find constraints (e.g., "abilities not hereditary")

- [ ] Step 4: Check for exceptions
      Look for: Documented special cases
      Example: "Hollow lineage is exception to inheritance rule"

- [ ] Step 5: Verify ability is documented
      If NOT in character file: Flag as unestablished
      If in file: Cite specific section

- [ ] Step 6: Check for progression/stages
      Look for: Ability evolution over time
      Cross-reference: Timeline for when stages unlock
```

### Response Template

```markdown
Based on Characters/[Name].md and World/Power-System.md:

**Documented Abilities:**
- [Ability 1]: [description] (source: Characters/[Name].md)
- [Ability 2]: [description] (source: Characters/[Name].md)

**System Rules:**
- [Rule affecting this ability] (source: CORE_PRINCIPLES.md)

**Ability Progression:**
- Stage 1: [description] at age [X]
- Stage 2: [description] at age [Y]
(source: Characters/[Name].md, Timeline.md)

**Limitations:**
- [Limitation 1]
- [Limitation 2]

**Not Yet Defined:**
- [Unclear aspect]

**Verification Status:** [✅/⚠️]
```

---

## Cross-Protocol Verification

### When Multiple Protocols Apply

**Example:** "What was X doing when Y died?"
- Involves: Character X (Protocol 2), Event (Protocol 3), Timeline (Protocol 4)

**Execute ALL applicable protocols:**

```
1. Protocol 2: Verify X's documented history
2. Protocol 3: Verify Y's death event details
3. Protocol 4: Verify timeline placement
4. Cross-reference: All sources consistent?
```

---

## Bidirectional Relationship Verification (Sub-Protocol)

### Used By: Protocol 1 (Relationships)

### Checklist

```
Relationship: A [type] B

- [ ] Character A's file mentions B
      Location: "Relationships" section
      Type stated: [type]

- [ ] Character B's file mentions A
      Location: "Relationships" section
      Type stated: [reciprocal type]

- [ ] Relationships.md has entry
      Search for: A ↔ B entry
      Entry exists: [Yes/No]

- [ ] Types are reciprocal
      A → B: [type]
      B → A: [reciprocal type]
      Valid pairs: mentor↔mentee, ally↔ally, enemy↔enemy, etc.

- [ ] Timeline is consistent
      Relationship start: [date/age] in A's file
      Relationship start: [date/age] in B's file
      Match: [Yes/No]

- [ ] Current status matches
      A's file status: [active/deceased/estranged]
      B's file status: [active/deceased/estranged]
      Match: [Yes/No]
```

### Verification Results

**All checks pass:**
```
✅ FULLY VERIFIED: Bidirectional, reciprocal, timeline-consistent
```

**Some checks fail:**
```
⚠️ PARTIALLY VERIFIED:
- ✅ Mentioned in both character files
- ❌ Relationships.md entry missing
- ⚠️ Timeline dates don't match

Action required: [List what needs updating]
```

**Critical failures:**
```
❌ ASYMMETRIC RELATIONSHIP:
- Character A mentions B as [type]
- Character B does NOT mention A
- Relationships.md has no entry

This relationship is not bidirectional. Cannot verify.
```

---

## Timeline Math Verification (Sub-Protocol)

### Used By: Protocol 4 (Timeline)

### Calculation Steps

```
Step 1: Extract birth year
Source: Characters/[Name].md
Birth year: [X] (or "Unknown")

Step 2: Extract event year
Source: Timeline.md
Event year: [Y] (or age-based reference)

Step 3: Calculate age
Formula: Age = Event Year - Birth Year
Calculation: [Y] - [X] = [Age]

Step 4: Cross-reference
Character file states: "I was [stated age] when [event]"
Calculated age: [Age]

Step 5: Verify
If Calculated = Stated: ✅ CONSISTENT
If Calculated ≠ Stated: ❌ CONTRADICTION
If Birth/Event unknown: ⚠️ PARTIAL DATA
```

### Response Format

```markdown
**Timeline Math Verification:**

Character: [Name]
Birth: Year [X] (source: Characters/[Name].md)
Event: [Event] in Year [Y] (source: Timeline.md)

**Calculation:**
[Y] - [X] = [Age] years old

**Cross-reference:**
Character file: "[exact quote about age]"
Calculated: [Age]
Status: [✅ Match / ❌ Mismatch]
```

---

## Constraint Compliance Check (Sub-Protocol)

### Used By: All protocols when suggesting new content

### Checklist

```
- [ ] Step 1: Read CORE_PRINCIPLES.md
      Tool: Read "CORE_PRINCIPLES.md"

- [ ] Step 2: Identify applicable constraints
      Narrative constraints: [list]
      Character constraints: [list]
      Worldbuilding constraints: [list]
      Tone constraints: [list]

- [ ] Step 3: Check suggestion against each constraint
      Constraint 1: [compliant/violation]
      Constraint 2: [compliant/violation]

- [ ] Step 4: Check for documented exceptions
      Exception exists for: [situation]
      Source: [file, user message]

- [ ] Step 5: If violation detected
      Explain constraint to user
      Offer compliant alternative

- [ ] Step 6: If compliant
      Proceed with suggestion
      Note compliance in response
```

### Response Format (If Compliant)

```markdown
**Constraint Compliance:**
✅ Follows [constraint 1] (CORE_PRINCIPLES.md)
✅ Follows [constraint 2] (CORE_PRINCIPLES.md)
✅ Maintains [tone requirement]

Proceeding with suggestion.
```

### Response Format (If Violation)

```markdown
⚠️ **CONSTRAINT VIOLATION DETECTED:**

Your suggestion: [description]
Violates: "[constraint text]" (CORE_PRINCIPLES.md, user message [date])

**Rationale for constraint:** [why this rule exists]

**Compliant Alternative:**
[Alternative suggestion that follows constraint]

Would you like to:
A) Proceed with compliant alternative
B) Discuss modifying the constraint
```

---

## Protocol Execution Log

### For Session Summaries

After executing protocol, log in session summary:

```markdown
## Verification Performed

### Query: "[user question]"
**Protocol Executed:** Protocol [N] - [Name]

**Files Read:**
- [File 1]
- [File 2]
- [File 3]

**Checklist Status:**
- ✅ [Step 1 description]
- ✅ [Step 2 description]
- ⚠️ [Step 3 description] - [issue found]

**Result:** [✅ Verified / ⚠️ Partial / ❌ Contradiction / ❓ Unestablished]

**Response:** [How user query was answered]
```

---

## Protocol Override Conditions

### When NOT to Execute Protocol

**Skip verification if:**
1. User is brainstorming NEW content (marked as creative suggestion)
2. User is asking meta-questions about the system itself
3. User explicitly says "don't verify, just suggest"

**But still check CORE_PRINCIPLES constraints even when skipping verification.**

---

## Emergency Stop Conditions

### STOP and Ask User If:

1. ❌ **Critical Contradiction**
   - Files have conflicting information
   - Cannot determine which is canonical

2. ❌ **Asymmetric Relationship**
   - Relationship only mentioned in one file
   - Cannot verify bidirectionality

3. ❌ **Timeline Impossibility**
   - Age calculations produce negative numbers
   - Events occur in impossible order
   - Character exists before birth

4. ❌ **Constraint Violation**
   - Suggestion violates CORE_PRINCIPLES
   - No compliant alternative obvious

5. ❌ **Required File Missing**
   - Cannot find character file that should exist
   - Timeline.md or Relationships.md missing

**Never proceed past emergency stop. Always ask user for resolution.**

---

## Quick Reference Chart

| Query Type | Primary Files | Tools | Output |
|------------|---------------|-------|--------|
| Relationship | Characters/A.md, Characters/B.md, Relationships.md | Read (3x), Grep | Bidirectional verification |
| Backstory | Characters/X.md, Timeline.md | Read, Grep (vault-wide) | Established vs gaps |
| Plot Event | Story/Arc N.md, Timeline.md, Characters/*.md | Read (multiple), Grep | Event details + consistency |
| Timeline | Timeline.md, Characters/*.md | Read, Calculate | Age verification + math |
| Worldbuilding | World/Topic.md, CORE_PRINCIPLES.md | Read, Grep | System rules + exceptions |
| Abilities | Characters/X.md, World/Power-System.md | Read | Documented powers + limits |

---

**Last Updated:** 2026-01-12
**System Version:** 1.0
**Status:** Mandatory for all agents
