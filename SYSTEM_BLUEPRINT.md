# System Blueprint - Complete Architecture Specification

> **For agents replicating this system:** This document contains the complete specification. Follow exactly to replicate.

---

## 🏗️ Architecture Overview

### System Design Philosophy

```
┌─────────────────────────────────────────────┐
│            USER INTERACTION                  │
└──────────────────┬──────────────────────────┘
                   ↓
         ┌─────────────────────┐
         │   CLAUDE CODE AGENT │
         └──────────┬───────────┘
                    ↓
     ┌──────────────────────────────┐
     │  SESSION INITIALIZATION      │
     │  1. Read README.md           │
     │  2. Read AGENT_INSTRUCTIONS  │
     │  3. Read CORE_PRINCIPLES     │
     │  4. Read recent _Sessions    │
     └──────────┬───────────────────┘
                ↓
     ┌──────────────────────────────┐
     │  QUERY PROCESSING            │
     │  1. Identify query type      │
     │  2. Execute verification     │
     │  3. Check constraints        │
     │  4. Cite sources             │
     └──────────┬───────────────────┘
                ↓
     ┌──────────────────────────────┐
     │  VERIFICATION LAYER          │
     │  - Pre-flight checklists     │
     │  - Red flag detection        │
     │  - Cross-reference sources   │
     │  - Constraint checking       │
     └──────────┬───────────────────┘
                ↓
     ┌──────────────────────────────┐
     │  FILE SYSTEM (Source of Truth)│
     │  - Project files             │
     │  - CORE_PRINCIPLES           │
     │  - PROJECT_MAP               │
     │  - CONTROLLED_VOCABULARIES   │
     └──────────┬───────────────────┘
                ↓
     ┌──────────────────────────────┐
     │  RESPONSE WITH CITATIONS     │
     │  Format: [Answer]            │
     │  Sources: [Files]            │
     │  Status: ✅/⚠️/❓            │
     └──────────────────────────────┘
```

---

## 📁 File Structure Specification

### Required Files (Project Root)

| File | Size | Purpose | Customization Required |
|------|------|---------|----------------------|
| `README.md` | ~100 lines | Entry point for agents | Yes - project name |
| `CORE_PRINCIPLES.md` | ~300 lines | Project constraints | Yes - all constraints |
| `PROJECT_MAP.md` | Variable | Entity relationships | Yes - relationships |
| `PROJECT_TIMELINE.md` | Variable | Chronology (optional) | Optional |

### Required System Files (`_System/`)

| File | Size | Purpose | Customization Required |
|------|------|---------|----------------------|
| `AGENT_INSTRUCTIONS.md` | ~660 lines | Master guide | Minimal |
| `VERIFICATION_PROTOCOLS.md` | ~715 lines | Pre-flight checklists | Minimal |
| `ANTI_HALLUCINATION_SYSTEM.md` | ~825 lines | Red flag detection | None |
| `CITATION_STANDARDS.md` | ~728 lines | Citation rules | None |
| `CONTROLLED_VOCABULARIES.md` | ~547 lines | Standard terminology | Yes - all terms |
| `WORKFLOW_GUIDE.md` | ~1120 lines | Step-by-step processes | Minimal |

**Total:** ~5,589 lines of system documentation

### Folders

| Folder | Purpose | Auto-Created | Contains |
|--------|---------|--------------|----------|
| `_System/` | System infrastructure | No | 6 system files |
| `_Sessions/` | Conversation logs | Yes | Session summaries |
| `Templates/` | Content templates | No | Entity templates |

---

## 🔗 File Dependencies

### Dependency Graph

```
README.md
  ├─→ _System/AGENT_INSTRUCTIONS.md (must read)
  ├─→ CORE_PRINCIPLES.md (must read)
  └─→ _Sessions/*.md (if exist)

_System/AGENT_INSTRUCTIONS.md
  ├─→ _System/VERIFICATION_PROTOCOLS.md (references)
  ├─→ _System/CONTROLLED_VOCABULARIES.md (references)
  ├─→ _System/ANTI_HALLUCINATION_SYSTEM.md (references)
  ├─→ _System/CITATION_STANDARDS.md (references)
  └─→ CORE_PRINCIPLES.md (must check)

_System/VERIFICATION_PROTOCOLS.md
  └─→ _System/CONTROLLED_VOCABULARIES.md (checks terms)

_System/WORKFLOW_GUIDE.md
  ├─→ CORE_PRINCIPLES.md (constraint checks)
  ├─→ PROJECT_MAP.md (relationship updates)
  └─→ _System/CONTROLLED_VOCABULARIES.md (term usage)
```

**Critical Path:**
1. Agent reads `README.md`
2. README directs to `_System/AGENT_INSTRUCTIONS.md`
3. AGENT_INSTRUCTIONS directs to `CORE_PRINCIPLES.md`
4. AGENT_INSTRUCTIONS references all other system files as needed

---

## 🔄 Agent Workflow Specification

### Phase 1: Session Initialization

**Trigger:** New conversation starts OR agent context reset

**Steps:**
1. Read `README.md` (80-100 lines, ~300 tokens)
2. Read `_System/AGENT_INSTRUCTIONS.md` (660 lines, ~2000 tokens)
3. Read `CORE_PRINCIPLES.md` (200-500 lines, ~800 tokens)
4. Check `_Sessions/` for recent summaries (read latest 2-3, ~600 tokens each)

**Total cost:** ~4000-5000 tokens (one-time per session)

**Result:** Agent is initialized with:
- ✅ System architecture knowledge
- ✅ Project constraints
- ✅ Recent context
- ✅ Verification protocols

---

### Phase 2: Query Processing

**Trigger:** User asks a question or requests action

**Steps:**
1. **Identify query type** (relationship / fact / timeline / code / etc.)
2. **Select verification protocol** from `VERIFICATION_PROTOCOLS.md`
3. **Execute pre-flight checklist:**
   - Find relevant files (Glob/Grep)
   - Read files (Read tool)
   - Cross-reference (compare sources)
   - Check for contradictions
4. **Check constraints** in `CORE_PRINCIPLES.md`
5. **Run red flag self-check** (`ANTI_HALLUCINATION_SYSTEM.md`)
6. **Format response with citations** (`CITATION_STANDARDS.md`)

**Token cost:** ~100-200 tokens overhead per query

---

### Phase 3: Content Creation/Modification

**Trigger:** User asks to create/modify entity or relationship

**Steps:**
1. **Pre-creation checks:**
   - Entity exists? (Glob/Grep search)
   - Violates constraints? (Check CORE_PRINCIPLES.md)
   - Uses standard terms? (Check CONTROLLED_VOCABULARIES.md)
2. **Check controlled vocabularies:**
   - Read `CONTROLLED_VOCABULARIES.md`
   - Use ONLY standardized terms
   - Don't create variations
3. **Create/modify content:**
   - Use template from `Templates/`
   - Fill with verified information
   - Follow project conventions
4. **Update related files:**
   - If relationship: Update BOTH entity files + PROJECT_MAP.md
   - If timeline event: Update PROJECT_TIMELINE.md
   - If constraint: Update CORE_PRINCIPLES.md
5. **Verify consistency:**
   - Run bidirectional checks
   - Verify terminology matches controlled vocab
   - Check no contradictions introduced

---

### Phase 4: Session End

**Trigger:** Significant work done (30+ min) OR conversation ending

**Steps:**
1. **Evaluate if summary needed:**
   - Duration > 30 minutes? OR
   - Major decisions made? OR
   - New constraints added? OR
   - Multiple files modified?
2. **If yes, create session summary:**
   - Use `Templates/Session-Summary-Template.md`
   - Preserve important user messages (verbatim)
   - List facts established
   - List decisions made
   - List files modified
   - Add action items
3. **Save to `_Sessions/`:**
   - Filename: `YYYY-MM-DD-Session-NNN.md`
   - Auto-increment session number

---

## 🛡️ Anti-Hallucination System

### Red Flag Detection Patterns

**Pattern 1: Hedge Language**
```
Trigger phrases:
- "I think..."
- "Probably..."
- "It seems like..."
- "I believe..."

Action: STOP → Read actual files → Respond with facts or "not established"
```

**Pattern 2: Inventing Details**
```
Check: Am I describing something NOT in any file?

Example:
- ❌ "Character X has red hair" (not in character file)
- ✅ "Character X's appearance is not yet established"

Action: If not in files, say "not yet established"
```

**Pattern 3: Uncited Claims**
```
Check: Can I cite a source file for this claim?

Example:
- ❌ "The API uses OAuth" (no source)
- ✅ "The API uses OAuth (source: docs/auth.md)"

Action: ALWAYS cite source file for factual claims
```

**Pattern 4: Assumed Relationships**
```
Check: Does relationship exist in BOTH entity files + PROJECT_MAP?

Example:
- File A mentions B ✓
- File B mentions A ? ← CHECK THIS
- PROJECT_MAP has entry ? ← CHECK THIS

Action: If asymmetric, flag it
```

**Pattern 5: Non-Standard Terminology**
```
Check: Am I using term from CONTROLLED_VOCABULARIES?

Example:
- ❌ "opponent" (not in vocab)
- ✅ "enemy" (standardized term)

Action: Use ONLY terms from CONTROLLED_VOCABULARIES.md
```

**Pattern 6: Constraint Violation**
```
Check: Does suggestion violate CORE_PRINCIPLES?

Example:
- CORE_PRINCIPLES: "Never use eval()"
- Suggestion: "Use eval() to..."  ← VIOLATION

Action: Explain constraint, offer alternative
```

**Pattern 7: Contradicting Established Facts**
```
Check: Does new info contradict existing files?

Example:
- File A: "Happened in 2020"
- New claim: "Happened in 2021" ← CONTRADICTION

Action: Flag contradiction, ask user which is correct
```

---

## 📋 Verification Protocol Specification

### Protocol Structure

Each verification protocol has:
1. **Trigger** - When to use this protocol
2. **Pre-flight Checklist** - Steps to execute (in order)
3. **Verification Checks** - What to verify
4. **Response Format** - How to format the answer

### Example Protocol: Entity Relationship Verification

```yaml
protocol_name: "Entity Relationship Verification"
protocol_id: "PROTO-001"

trigger:
  - User asks about relationship between two entities
  - Example: "What's X's relationship with Y?"

pre_flight_checklist:
  - step: 1
    action: "Find Entity A's file"
    tool: "Glob or Grep"

  - step: 2
    action: "Find Entity B's file"
    tool: "Glob or Grep"

  - step: 3
    action: "Read Entity A's file"
    tool: "Read"
    focus: "Relationships section"

  - step: 4
    action: "Read Entity B's file"
    tool: "Read"
    focus: "Relationships section"

  - step: 5
    action: "Read PROJECT_MAP.md"
    tool: "Read"
    focus: "Search for A ↔ B entry"

  - step: 6
    action: "Check standardized terms"
    tool: "Read"
    file: "_System/CONTROLLED_VOCABULARIES.md"

  - step: 7
    action: "Verify bidirectionality"
    checks:
      - "A's file mentions B?"
      - "B's file mentions A?"
      - "PROJECT_MAP has entry?"

  - step: 8
    action: "Check term consistency"
    verify: "Relationship types match (if A says 'dependency', B says 'dependency_of')"

  - step: 9
    action: "Identify contradictions"
    compare: "All sources match? Any conflicts?"

verification_status:
  - fully_verified: "✅ All checks passed, bidirectional, consistent"
  - partially_verified: "⚠️ Some sources missing or incomplete"
  - contradiction_detected: "❌ Sources conflict"
  - not_established: "❓ Relationship not documented"

response_format: |
  Based on [sources]:

  [Answer about relationship]

  **Bidirectional Verification:**
  - Entity A's file: "[quote]"
  - Entity B's file: "[quote]"
  - PROJECT_MAP.md: [status]

  **Verification Status:** [✅/⚠️/❌/❓]

  **Sources:** [file list]
```

---

## 🎯 Controlled Vocabularies Specification

### Purpose

Prevent terminology drift by enforcing **ONE TERM PER CONCEPT**.

### Structure

```markdown
## 1. [Category Name] (Standardized List)

### Core Principle: ONE TERM PER CONCEPT

**Use these EXACT terms. Do not create variations.**

### [Subcategory]

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `standard_term` | `reciprocal_term` | When to use | Example usage |

**DON'T use:** variation1, variation2, variation3 (use `standard_term`)
```

### Required Sections (Customize for Project)

1. **Relationship Types** - How entities connect
2. **Status Terms** - Current state (active/deprecated/etc)
3. **Entity Types** - Categories of entities
4. **Event Types** - Types of changes/actions
5. **Tag Taxonomy** - Standardized tags

### Enforcement

**Before creating any tag or relationship:**
1. Agent MUST read CONTROLLED_VOCABULARIES.md
2. Agent MUST use exact term from file
3. Agent MUST NOT create variations
4. If term doesn't exist: ASK user to approve adding it

---

## 💾 Session Summary Specification

### When to Create

**Create session summary if ANY:**
- Session duration > 30 minutes
- Major decision made
- New constraint added to CORE_PRINCIPLES
- Multiple files modified (>5)
- User explicitly requests

### Required Sections

1. **Metadata** (YAML frontmatter)
   - Date, session number, duration, status

2. **Important User Messages** (Verbatim)
   - Exact quotes with timestamps
   - What they apply to
   - Status

3. **Decisions Made**
   - Table: Decision | Rationale | Affected Files

4. **Facts Established**
   - Table: Fact | Source Files | Verified

5. **Action Items**
   - Checkboxes for next session

6. **Files Modified**
   - List with what changed

7. **Constraints Added**
   - Any new rules added to CORE_PRINCIPLES

### Filename Format

```
_Sessions/YYYY-MM-DD-Session-NNN.md
```

Example: `_Sessions/2026-01-12-Session-001.md`

---

## 🔗 Bidirectional Relationship Enforcement

### Principle

**All relationships MUST exist in:**
1. Entity A's file
2. Entity B's file
3. PROJECT_MAP.md (central registry)

### Verification Process

```python
def verify_relationship(entity_a, entity_b, relationship_type):
    """
    Verify relationship is bidirectional
    """
    # Check Entity A's file
    a_file = read_file(f"path/to/{entity_a}.md")
    a_mentions_b = relationship_mentioned(a_file, entity_b, relationship_type)

    # Check Entity B's file
    b_file = read_file(f"path/to/{entity_b}.md")
    b_mentions_a = relationship_mentioned(b_file, entity_a, reciprocal_type)

    # Check PROJECT_MAP
    project_map = read_file("PROJECT_MAP.md")
    map_has_entry = relationship_documented(project_map, entity_a, entity_b)

    # Verify all three
    if a_mentions_b and b_mentions_a and map_has_entry:
        return "✅ Fully verified (bidirectional)"
    elif a_mentions_b or b_mentions_a or map_has_entry:
        return "⚠️ Asymmetric - needs update"
    else:
        return "❓ Not established"
```

### Update Process

**When creating relationship:**
1. Determine relationship type from CONTROLLED_VOCABULARIES
2. Create entry in Entity A's file (mentions B)
3. Create entry in Entity B's file (mentions A with reciprocal type)
4. Create entry in PROJECT_MAP.md (documents A ↔ B)
5. Verify all three locations match

**Checklist format:**
```markdown
- [ ] Updated Entity A file
- [ ] Updated Entity B file
- [ ] Updated PROJECT_MAP.md
- [ ] Verified relationship types are reciprocal
- [ ] Verified all locations use standard terms from CONTROLLED_VOCABULARIES
```

---

## 📊 Token Budget Specification

### Session Initialization

| Component | Tokens | Frequency |
|-----------|--------|-----------|
| README.md | ~300 | Once per session |
| AGENT_INSTRUCTIONS.md | ~2000 | Once per session |
| CORE_PRINCIPLES.md | ~500-1000 | Once per session |
| Recent session summaries (2-3) | ~1200-1800 | Once per session |
| **Total** | **~4000-5000** | **Once per session** |

### Per Query Overhead

| Component | Tokens | Frequency |
|-----------|--------|-----------|
| Verification protocol | ~50-100 | Per query |
| File reads (2-5 files) | ~500-2000 | Per query |
| Constraint check | ~50 | Per query |
| Red flag self-check | ~50 | Per query |
| **Total** | **~650-2200** | **Per query** |

### Session Summary Creation

| Component | Tokens | Frequency |
|-----------|--------|-----------|
| Summary generation | ~600-800 | End of significant session |

### Efficiency Notes

- System overhead is ~5-10% of total token usage
- Most tokens spent on actual project work
- One-time init cost amortized across entire session
- Verification prevents expensive hallucination correction

---

## 🔧 Customization Points

### Must Customize (Project-Specific)

1. **CORE_PRINCIPLES.md**
   - Replace ALL `{{placeholders}}`
   - Add project-specific constraints
   - Remove irrelevant sections

2. **CONTROLLED_VOCABULARIES.md**
   - Define relationship types for your project
   - Define status terms
   - Define entity types
   - Define tag taxonomy

3. **README.md**
   - Project name and description
   - Verify wikilinks to system files

### Optional Customization

1. **VERIFICATION_PROTOCOLS.md**
   - Add project-specific protocol if needed
   - Usually can use as-is

2. **AGENT_INSTRUCTIONS.md**
   - Usually can use as-is
   - May add project-specific workflow

3. **PROJECT_TIMELINE.md**
   - Customize format for your project
   - Or delete if chronology doesn't matter

### Never Customize (Use As-Is)

1. **ANTI_HALLUCINATION_SYSTEM.md** - Generic, works for all projects
2. **CITATION_STANDARDS.md** - Generic citation rules
3. **WORKFLOW_GUIDE.md** - Usually can use as-is

---

## ✅ Verification Checklist for Replicated System

**System is correctly replicated when:**

### File Structure
- [ ] All folders exist (_System, _Sessions, Templates)
- [ ] All required files at root exist
- [ ] All 6 _System files exist
- [ ] File names match exactly (case-sensitive)

### Customization
- [ ] CORE_PRINCIPLES.md has no `{{placeholders}}`
- [ ] CONTROLLED_VOCABULARIES.md customized for project
- [ ] README.md has project name
- [ ] README.md has [[wikilinks]] to system files

### Functionality
- [ ] Agent can read README at session start
- [ ] README directs agent to AGENT_INSTRUCTIONS
- [ ] AGENT_INSTRUCTIONS references all other system files
- [ ] Agent can cite CORE_PRINCIPLES when asked
- [ ] Agent uses terms from CONTROLLED_VOCABULARIES

### Integration Test
- [ ] Start fresh agent, say "Initialize"
- [ ] Agent reads system files
- [ ] Ask factual question
- [ ] Agent cites sources with verification status
- [ ] Suggest something violating CORE_PRINCIPLES
- [ ] Agent explains constraint and offers alternative
- [ ] Create relationship between two entities
- [ ] Agent updates both files + PROJECT_MAP bidirectionally
- [ ] Session end: Summary created in _Sessions

---

## 📈 Success Metrics

**System is working correctly when:**

- ✅ Agent never hallucinates facts (checks files first)
- ✅ Agent always cites sources for factual claims
- ✅ Agent checks CORE_PRINCIPLES before suggestions
- ✅ Agent uses ONLY terms from CONTROLLED_VOCABULARIES
- ✅ All relationships are bidirectional
- ✅ Context survives conversation compaction (session summaries)
- ✅ Agent says "not yet established" for gaps instead of guessing

**Failure indicators:**

- ❌ Agent makes claims without citing sources
- ❌ Agent invents details not in files
- ❌ Agent uses non-standard terminology
- ❌ Agent violates CORE_PRINCIPLES constraints
- ❌ Relationships are asymmetric
- ❌ Agent forgets constraints after compaction

---

**This specification is complete. Follow exactly to replicate the system.**

**Estimated replication time:**
- With templates: 30-60 minutes
- From scratch (using this spec): 2-4 hours
- Testing & validation: 30 minutes

**Total:** 1-5 hours depending on method and project complexity
