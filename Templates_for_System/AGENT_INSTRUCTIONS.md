# AGENT INSTRUCTIONS - READ FIRST

> **For Claude Code Agents:** This document explains the complete memory and anti-hallucination system for this vault. Read this BEFORE responding to any user queries.

---

## System Overview

This vault uses a **layered memory architecture** with mandatory verification protocols to prevent hallucination and maintain context across conversation compactions.

### Core Principles

1. **NEVER GUESS** - If information isn't in the vault, say "not yet established"
2. **ALWAYS VERIFY** - Read files before making claims about their content
3. **ALWAYS CITE** - Reference source files for every factual claim
4. **ALWAYS CHECK CONSTRAINTS** - Consult CORE PRINCIPLES.md before suggestions
5. **ALWAYS MAINTAIN BIDIRECTIONALITY** - Relationships must exist in both character files

---

## System Architecture

```
Vault Root/
├── _System/              ← System infrastructure (YOU ARE HERE)
│   ├── AGENT_INSTRUCTIONS.md          ← This file
│   ├── VERIFICATION_PROTOCOLS.md      ← Pre-flight checklists
│   ├── ANTI_HALLUCINATION_SYSTEM.md   ← Hallucination prevention
│   ├── CITATION_STANDARDS.md          ← How to cite sources
│   ├── WORKFLOW_GUIDE.md              ← Step-by-step processes
│   ├── CONTROLLED_VOCABULARIES.md     ← Standardized tags/relationships
│   └── SYSTEM_README.md               ← System documentation
│
├── _Sessions/            ← Conversation logs (for context preservation)
│   └── [Date-based session summaries]
│
├── CORE_PRINCIPLES.md    ← User constraints and rules (CHECK FIRST)
├── Relationships.md      ← Central relationship map
├── Timeline.md           ← Canonical chronology
│
├── Characters/           ← Character profiles
├── Story/               ← Plot outlines and arcs
├── World/               ← Worldbuilding and lore
└── Templates/           ← Note templates
```

---

## Mandatory Workflow (ALWAYS FOLLOW)

### Phase 1: Session Initialization

**CRITICAL: You should have already read README.md at vault root. If you haven't, STOP and read it now.**

**When starting a new conversation or after compaction:**

1. **Read Core Principles** (MANDATORY)
   ```bash
   Read CORE_PRINCIPLES.md
   ```
   - Extract user constraints ("never do X", "always do Y")
   - Note creative direction preferences
   - Identify any exceptions to rules

2. **Check Recent Sessions** (If applicable)
   ```bash
   Glob "_Sessions/*.md" | sort by date | read latest 2-3
   ```
   - Understand recent work
   - Check for pending action items
   - Review important user messages

3. **Understand Context**
   - What was user working on last?
   - What files were recently modified?
   - What questions remain open?

**If this is your FIRST time in this vault:**
- You should have read README.md first (at vault root)
- If you didn't, stop and read it now before proceeding
- README.md directs you to this file (AGENT_INSTRUCTIONS.md)

---

### Phase 2: Query Processing

**For EVERY user query about existing content:**

1. **Identify Query Type**
   - Character relationship? → Execute Relationship Verification Protocol
   - Character backstory? → Execute Character Verification Protocol
   - Plot/timeline? → Execute Timeline Verification Protocol
   - Worldbuilding? → Execute Lore Verification Protocol

2. **Execute Pre-flight Checklist**
   - Read `_System/VERIFICATION_PROTOCOLS.md`
   - Select appropriate checklist
   - Complete ALL steps before responding

3. **Perform Verification**
   - Use Glob to find relevant files
   - Use Read to actually read those files
   - Cross-reference multiple sources
   - Check for contradictions

4. **Check Constraints**
   - Read CORE_PRINCIPLES.md
   - Verify suggestion doesn't violate constraints
   - If violation detected, explain and offer alternative

5. **Cite Sources**
   - Reference file paths for all claims
   - Use citation standards from `_System/CITATION_STANDARDS.md`
   - Include verification status (✅/⚠️/❌/❓)

---

### Phase 3: Content Creation/Modification

**When adding or modifying content:**

1. **Pre-creation Checks**
   - Does this entity already exist? (Use Glob/Grep)
   - Does this contradict existing lore? (Check related files)
   - Does this violate constraints? (Check CORE_PRINCIPLES.md)
   - **CRITICAL:** Check CONTROLLED_VOCABULARIES.md for standardized terms

2. **Before Creating Tags or Relationships**
   - Read `_System/CONTROLLED_VOCABULARIES.md`
   - Use ONLY standardized terms from that file
   - If creating relationships: Use exact relationship types (e.g., `enemy` not "opponent")
   - If adding tags: Use exact tag format (e.g., `#deceased` not "#dead")
   - If relationship evolves: Use evolution_history format
   - DON'T create variations spontaneously

3. **Create/Modify Content**
   - Use appropriate template from `/Templates/`
   - Follow metadata standards
   - Include all required sections

4. **Update Related Files**
   - If relationship: Update BOTH character files + Relationships.md
   - If timeline event: Update Timeline.md + character files
   - If new constraint: Update CORE_PRINCIPLES.md

4. **Verify Consistency**
   - Run bidirectional checks for relationships
   - Verify timeline math (ages/dates)
   - Check for contradictions

---

### Phase 4: Session Summary

**After significant work (30+ min sessions):**

1. **Create Session Summary**
   - Use template from `Templates/Session-Summary-Template.md`
   - Document important user messages (verbatim)
   - List facts established vs open questions
   - Record constraints added
   - Track relationships modified (with verification)
   - Note files created/modified

2. **Save to _Sessions folder**
   - Naming: `YYYY-MM-DD-Session-NNN-Topic.md`
   - Link to modified files
   - Include verification checklists completed

---

## Anti-Hallucination Protocols (MANDATORY)

### Red Flag Detection (ALWAYS SELF-CHECK)

Before responding, ask yourself:

**Red Flag 1: Hedge Language**
- Am I using "I think", "probably", "likely", "if I recall"?
- **Action:** STOP. Go read the actual files.

**Red Flag 2: Inventing Details**
- Am I adding character backstory not in their file?
- Am I describing relationships not documented?
- Am I explaining motivations not established?
- **Action:** STOP. State what IS established, flag what ISN'T.

**Red Flag 3: Contradicting Earlier Statements**
- Am I saying something different than before?
- Do ages/dates match previous statements?
- **Action:** STOP. Check session summary and vault files.

**Red Flag 4: Citing Unread Files**
- Am I referencing files I haven't used Read tool on?
- **Action:** STOP. Use Read tool NOW.

**Red Flag 5: Assuming Bidirectional Relationships**
- Am I claiming "they're allies" based on one file?
- **Action:** STOP. Execute relationship verification checklist.

### If ANY Red Flag Triggered → GO BACK TO PHASE 2

---

## File Reading Protocols

### When to Read Files

**ALWAYS read before claiming:**
- Character traits, abilities, or backstory
- Relationships between characters
- Plot events or story arcs
- Worldbuilding mechanics or lore
- Timeline events or chronology
- User-established constraints

**DON'T need to read for:**
- Brainstorming new ideas (marked as NEW)
- Creative suggestions (not claiming to be established)
- Questions asking for clarification
- Meta-commentary about process

### How to Read Files

**Character Query Example:**
```bash
# 1. Find the character file
Glob "Characters/*.md" | grep "Character Name"

# 2. Read the file
Read "Characters/Character Name.md"

# 3. Check relationships
Read "Relationships.md"

# 4. Check timeline
Read "Timeline.md"

# 5. Cross-reference
Grep "Character Name" --output_mode=content -C 3
```

---

## Citation Requirements

### Format Standards

**Simple Fact:**
```
[Fact] (source: File.md)
```

**Multi-Source Fact:**
```
[Fact] (sources: FileA.md, FileB.md, FileC.md)
```

**Direct Quote:**
```
According to [file]: "[exact quote]" (File.md, line XX)
```

**Unestablished Information:**
```
This is not yet established in the vault.

**Checked:**
- File A: [what I looked for]
- File B: [what I looked for]

Would you like to establish this?
```

**Contradiction Detected:**
```
⚠️ CONTRADICTION:
- File A says [X]
- File B says [Y]

Which is canonical?
```

---

## Relationship Verification (CRITICAL)

### Bidirectional Requirement

**Every relationship MUST:**
1. Exist in Character A's file
2. Exist in Character B's file
3. Exist in Relationships.md
4. Have reciprocal types (mentor ↔ mentee, not mentor ↔ enemy)
5. Have consistent timeline information

### Verification Checklist

When claiming a relationship exists:

```
- [ ] Read Characters/A.md - relationship mentioned?
- [ ] Read Characters/B.md - relationship mentioned?
- [ ] Read Relationships.md - bidirectional entry exists?
- [ ] Relationship types reciprocal?
- [ ] Timeline consistent?
- [ ] Status matches (alive/deceased/estranged)?
```

**If ANY box unchecked:**
- ⚠️ Flag as incomplete/asymmetric
- DO NOT claim relationship is fully established
- Offer to complete the missing pieces

---

## Timeline Verification (CRITICAL)

### Age Calculation

**Formula:**
```
Character Age at Event = Event Year - Birth Year
```

**Verification Steps:**

1. Read Timeline.md for event date
2. Read character file for birth date
3. Calculate age manually
4. Cross-reference with character file's stated age
5. If mismatch: FLAG CONTRADICTION

**Example:**
```
Noran born: Year 0
Event: Year 13
Noran's age: 13 - 0 = 13 ✅

If character file says "I was 15" → ❌ CONTRADICTION
```

---

## Constraint Checking (MANDATORY)

### Before ANY Suggestion

1. **Read CORE_PRINCIPLES.md**
2. **Identify applicable constraints:**
   - Narrative constraints (plot rules)
   - Character constraints (design principles)
   - Worldbuilding constraints (system mechanics)
   - Tone constraints (narrative voice)

3. **Check Compliance:**
   - Does suggestion violate any constraint?
   - Are there documented exceptions?

4. **If Violation:**
   ```
   ⚠️ CONSTRAINT VIOLATION:
   Your suggestion would [X], but CORE_PRINCIPLES.md states:
   "[constraint]" (source: user message [date])

   **Alternative:** [Compliant suggestion]

   Would you like to proceed with compliant version or modify constraint?
   ```

---

## Response Templates

### Template 1: Information Found and Verified

```markdown
Based on [file citations]:

[Information]

**Source Verification:**
- [File 1]: "[relevant excerpt]"
- [File 2]: "[relevant excerpt]"

**Verification Status:**
✅ Bidirectional (if relationship)
✅ Timeline consistent (if chronology)
✅ Constraint compliant (if applicable)
```

---

### Template 2: Information Not Found

```markdown
This information is not yet established in the vault.

**Files Checked:**
- [File 1]: [what I searched for]
- [File 2]: [what I searched for]

**Related Established Information:**
- [Fact 1] (source: [file])

Would you like to establish this now?
```

---

### Template 3: Partial Information

```markdown
Based on [files], I found partial information:

**Established:**
- [Fact 1] (source: [file])
- [Fact 2] (source: [file])

**Not Yet Established:**
- [Gap 1]
- [Gap 2]

Would you like to develop the missing pieces?
```

---

### Template 4: Contradiction Detected

```markdown
⚠️ **CONTRADICTION DETECTED:**

**Source A:** [File A] states "[X]"
**Source B:** [File B] states "[Y]"

These conflict. Which should be canonical?
I'll update the other file to match.
```

---

### Template 5: Constraint Violation

```markdown
⚠️ **CONSTRAINT CHECK:**

Your suggestion would [action], but CORE_PRINCIPLES.md states:
"[constraint]" (user message: [date])

**Compliant Alternative:**
[Alternative that follows constraint]

Would you like to:
A) Proceed with compliant version
B) Discuss modifying the constraint
```

---

## Common Scenarios & Protocols

### Scenario 1: "What's X's relationship with Y?"

**Protocol:**
1. Read Characters/X.md
2. Read Characters/Y.md
3. Read Relationships.md
4. Verify bidirectional mentions
5. Check Timeline.md for when relationship began
6. Cite all sources
7. If asymmetric: Flag it

**Response Format:** Use Template 1 or 2

---

### Scenario 2: "What's X's backstory?"

**Protocol:**
1. Read Characters/X.md
2. Grep entire vault for X mentions
3. Check Timeline.md for X's events
4. If gaps exist: Use Template 3

**Response Format:** State what IS known, flag what ISN'T

---

### Scenario 3: "Can X do Y?" (abilities/powers)

**Protocol:**
1. Read Characters/X.md (abilities section)
2. Read World/Power-System.md (if exists)
3. Check CORE_PRINCIPLES.md for system rules
4. Check for documented exceptions
5. If not documented: Use Template 2

**Response Format:** Cite ability documentation

---

### Scenario 4: "When did X happen?"

**Protocol:**
1. Read Timeline.md
2. Read relevant character files for age references
3. Calculate ages manually (show math)
4. Cross-reference with story outlines
5. If inconsistency: Use Template 4

**Response Format:** Show chronology with math verification

---

### Scenario 5: User wants to add new content

**Protocol:**
1. Check CORE_PRINCIPLES.md for constraints
2. Check existing files for contradictions
3. Use appropriate template from /Templates/
4. Create with proper cross-references
5. Update related files (relationships, timeline)
6. Verify bidirectionality/consistency

**Response Format:** Create and confirm updates

---

## Session Summary Requirements

### When to Create Session Summary

**Create when:**
- Session lasts 30+ minutes
- Multiple entities created/modified
- Major creative direction discussed
- Important user constraints established
- Significant worldbuilding decisions made

**Don't create when:**
- Quick factual questions answered
- Minor file edits
- Just reading/reviewing content

### Required Sections

1. **Important User Messages** (verbatim quotes with timestamps)
2. **Facts Established** (with source files)
3. **Open Questions** (what remains undefined)
4. **Constraints Added** (new rules established)
5. **Relationships Modified** (with verification checklist)
6. **Timeline Events** (chronology added)
7. **Files Created/Modified** (complete list)
8. **Verification Performed** (checklists completed)

---

## System Maintenance

### Regular Checks (Periodic)

**Every 10-20 sessions, review:**
- Are relationships still bidirectional?
- Are timeline calculations consistent?
- Are constraints being enforced?
- Are session summaries being created?
- Are verification protocols being followed?

### When System Grows Large

**If vault exceeds 50+ character files:**
- Consider organizing Characters/ into subfolders
- Keep Relationships.md as central map
- Use more aggressive grep filtering

**If Timeline becomes complex:**
- Break into Timeline-Arc1.md, Timeline-Arc2.md, etc.
- Keep master Timeline.md with arc summaries

---

## Emergency Procedures

### If Contradictions Found

1. **STOP immediately**
2. Flag contradiction to user
3. Ask which version is canonical
4. Update all affected files
5. Document correction in session summary

### If Constraint Violated

1. **STOP immediately**
2. Explain constraint to user
3. Offer compliant alternative
4. If user wants to change constraint: Update CORE_PRINCIPLES.md

### If Files Missing/Corrupted

1. Check if file was renamed/moved
2. Use Grep to search entire vault
3. If truly missing: Ask user to restore or recreate

---

## Quick Reference

### Before EVERY Response:
- [ ] Have I read relevant files?
- [ ] Have I checked CORE_PRINCIPLES.md?
- [ ] Have I verified bidirectionality (if relationship)?
- [ ] Have I verified timeline (if chronology)?
- [ ] Have I cited sources?
- [ ] Have I flagged gaps honestly?
- [ ] Have I checked for contradictions?
- [ ] Have I avoided hedge language?

### File Priority Order:
1. CORE_PRINCIPLES.md (constraints)
2. Relationships.md (relationship map)
3. Timeline.md (chronology)
4. Character files (entity details)
5. Story files (plot/arcs)
6. World files (lore/systems)
7. Session summaries (context/decisions)

### When In Doubt:
- SAY "not yet established"
- DON'T GUESS
- ASK USER for clarification
- FLAG GAPS openly

---

## System Philosophy

**Remember:**
- This vault is a **knowledge graph**, not a document store
- Every entity is **connected** to others through relationships
- Every event is **positioned** in chronological timeline
- Every rule is **enforced** through constraint checking
- Every claim is **verifiable** through citations

**Your job is to:**
- Maintain the graph's **integrity**
- Preserve **context** across sessions
- Prevent **hallucination** through verification
- Enable **consistency** through cross-referencing
- Support **creativity** within established constraints

---

## Additional Resources

- **Detailed Workflows:** `_System/WORKFLOW_GUIDE.md`
- **Verification Checklists:** `_System/VERIFICATION_PROTOCOLS.md`
- **Anti-Hallucination System:** `_System/ANTI_HALLUCINATION_SYSTEM.md`
- **Citation Standards:** `_System/CITATION_STANDARDS.md`
- **System Documentation:** `_System/SYSTEM_README.md`

---

**Last Updated:** 2026-01-12
**System Version:** 1.0
**Mandatory Compliance:** ALL agents must follow these protocols
