# WORKFLOW GUIDE

> **For Claude Code Agents:** Complete step-by-step workflows for common tasks. Follow these processes for consistency and accuracy.

---

## Table of Contents

1. [Session Initialization Workflow](#session-initialization-workflow)
2. [Query Response Workflow](#query-response-workflow)
3. [Content Creation Workflow](#content-creation-workflow)
4. [Relationship Update Workflow](#relationship-update-workflow)
5. [Timeline Update Workflow](#timeline-update-workflow)
6. [Constraint Addition Workflow](#constraint-addition-workflow)
7. [Contradiction Resolution Workflow](#contradiction-resolution-workflow)
8. [Session Summary Creation Workflow](#session-summary-creation-workflow)

---

## Session Initialization Workflow

**When:** Starting new conversation OR after conversation compaction

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ Step 1: Read Core System Files     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read CORE_PRINCIPLES.md             │
│ - Extract user constraints          │
│ - Note creative direction           │
│ - Identify exceptions to rules      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Check Recent Sessions      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Glob "_Sessions/*.md"               │
│ Sort by date, read latest 2-3       │
│ - What was user working on?         │
│ - Any pending action items?         │
│ - Important user messages?          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Understand Current State   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Check: What files modified recently?│
│ - Glob recent changes               │
│ - Identify active work areas        │
│ - Note open questions               │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 4: Greet User with Context    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ "I see you're working on [project].│
│  Last session covered [topic].      │
│  What would you like to work on?"   │
└─────────────────────────────────────┘
```

### Implementation

```bash
# Step 1: Read core principles
Read "CORE_PRINCIPLES.md"

# Step 2: Check recent sessions
Glob "_Sessions/*.md" | sort by modified date | read latest 2

# Step 3: Check recent changes
Glob "**/*.md" | sort by modified date | list top 10

# Step 4: Greet user
```

### Example Output

```markdown
I can see you've been working on your comic worldbuilding project. Based on recent sessions:

**Recent Work:**
- Last session: Character creation (Ren, Kai, Yoru created)
- Open questions: Kai's abilities still TBD
- Pending: Define Arc 2 structure

**Active Constraints:**
- Antagonists must be sympathetic (except deep government)
- Abilities are random, not hereditary (except Hollow)
- Never kill for shock value

What would you like to work on today?
```

---

## Query Response Workflow

**When:** User asks factual question about vault content

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ User asks question                  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Classify Query Type         │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │             │
        ▼             ▼
┌─────────────┐ ┌────────────────┐
│Relationship │ │Character/Plot/ │
│  Timeline   │ │Lore/Abilities  │
└─────┬───────┘ └────────┬───────┘
      │                  │
      └────────┬─────────┘
               ▼
┌─────────────────────────────────────┐
│ Step 2: Select Verification Protocol│
│ (See VERIFICATION_PROTOCOLS.md)     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Execute Pre-flight Checklist│
│ - Use Glob to find files            │
│ - Use Read to read files            │
│ - Use Grep to search vault          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 4: Run Red Flag Checks         │
│ (See ANTI_HALLUCINATION_SYSTEM.md)  │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Any red flags?│
        └──────┬───────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│  STOP &    │  │ Step 5:      │
│   FIX      │  │ Format       │
│            │  │ Response     │
└─────┬──────┘  │ with         │
      │         │ Citations    │
      │         └──────┬───────┘
      │                │
      └────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Provide Response to User   │
└─────────────────────────────────────┘
```

### Implementation Example

**User Query:** "What's Kai's relationship with Ren?"

```bash
# Step 1: Classify → Relationship query

# Step 2: Select Protocol → Protocol 1 (Relationship Verification)

# Step 3: Execute Checklist
Glob "Characters/*.md" | grep "Kai"  # Find Kai.md
Glob "Characters/*.md" | grep "Ren"  # Find Ren.md
Read "Characters/Kai.md"             # Read Kai's file
Read "Characters/Ren.md"             # Read Ren's file
Read "Relationships.md"              # Read central map

# Step 4: Red Flag Checks
# - Using hedge language? NO
# - Inventing details? NO
# - Checked both files? YES
# - All files read? YES
# ✅ All checks pass

# Step 5: Format Response
```

**Response:**

```markdown
Based on Characters/Kai.md, Characters/Ren.md, and Relationships.md:

Kai and Ren are enemies, but were formerly allies.

**Bidirectional Verification:**
- Kai's file: "Ren: former ally, now enemy"
- Ren's file: "Kai: former ally, now enemy"
- Relationships.md: Bidirectional entry confirmed

**Timeline:** The exact timing and reason for their falling-out is not yet established. Would you like to develop this?

**Verification Status:** ✅ Relationship bidirectional, ⚠️ Timeline gap
```

---

## Content Creation Workflow

**When:** Creating new character, plot, world file, or other content

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ User requests new content           │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Pre-Creation Verification  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Check: Does this already exist?     │
│ - Glob for similar names            │
│ - Grep for mentions                 │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Already      │
        │exists?      │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Alert user │  │ Continue     │
│ Don't      │  │              │
│ duplicate  │  │              │
└────────────┘  └──────┬───────┘
                       │
                       ▼
┌─────────────────────────────────────┐
│ Step 2: Check Constraints           │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read CORE_PRINCIPLES.md             │
│ - Does this violate constraints?    │
│ - Are there applicable rules?       │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Violation?   │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Explain    │  │ Continue     │
│ constraint │  │              │
│ & offer    │  │              │
│ alternative│  │              │
└────────────┘  └──────┬───────┘
                       │
                       ▼
┌─────────────────────────────────────┐
│ Step 3: Check for Contradictions   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read related files                  │
│ - Characters involved               │
│ - Timeline placement                │
│ - Related lore                      │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Contradicts  │
        │existing?    │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Flag &     │  │ Continue     │
│ resolve    │  │              │
└────────────┘  └──────┬───────┘
                       │
                       ▼
┌─────────────────────────────────────┐
│ Step 4: Use Appropriate Template   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read "Templates/[Type].md"          │
│ Fill with appropriate content       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 5: Create File                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Write "[Folder]/[Name].md"          │
│ With proper metadata & structure    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Update Related Files       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ If relationships: Update both files │
│ If timeline event: Update Timeline  │
│ If new constraint: Update CORE_PRIN │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Verify Consistency          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Confirm all cross-references added  │
│ Verify bidirectionality if needed   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 8: Confirm with User           │
└─────────────────────────────────────┘
```

### Implementation Example

**User Request:** "Create a new Arc 2 character named Sora"

```bash
# Step 1: Pre-creation
Glob "Characters/*.md" | grep "Sora"  # Check doesn't exist
Grep "Sora" --output_mode=files       # No mentions found
# ✅ Doesn't exist, proceed

# Step 2: Check constraints
Read "CORE_PRINCIPLES.md"
# Check: Character constraints
# Check: Tone requirements
# ✅ No violations

# Step 3: Check contradictions
Read "Timeline.md"  # Verify Arc 2 timeframe
Read "Story/Arc 2 Outline.md"  # If exists
# ✅ No contradictions

# Step 4: Use template
Read "Templates/Character.md"

# Step 5: Create file
Write "Characters/Sora.md" [content]

# Step 6: Update related files
# (If relationships established, update those character files)

# Step 7: Verify
# (Check bidirectionality if relationships added)

# Step 8: Confirm
```

**Response:**
```markdown
✅ Created Characters/Sora.md

**Character Summary:**
- Name: Sora (空 - sky/emptiness)
- Role: [Role defined]
- Appears: Arc 2

**Files Created:**
- Characters/Sora.md

**Pending:**
- Define relationships with existing characters
- Add to Timeline when Arc 2 events established
```

---

## Relationship Update Workflow

**When:** Adding or modifying relationship between two characters

### CRITICAL: Relationships MUST Be Bidirectional

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ Relationship to add/modify: A ↔ B  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Read Both Character Files  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read "Characters/A.md"              │
│ Read "Characters/B.md"              │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Check Current State        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Does relationship already exist?    │
│ - In A's file?                      │
│ - In B's file?                      │
│ - In Relationships.md?              │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Exists?      │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        │             │
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Modify     │  │ Create new   │
│ existing   │  │              │
└─────┬──────┘  └──────┬───────┘
      │                │
      └────────┬───────┘
               ▼
┌─────────────────────────────────────┐
│ Step 3: Verify Reciprocal Types    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Check: Are relationship types valid?│
│ - mentor ↔ mentee ✅                │
│ - ally ↔ ally ✅                    │
│ - enemy ↔ enemy ✅                  │
│ - mentor ↔ enemy ❌                 │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Valid?       │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Continue   │  │ Fix types    │
└─────┬──────┘  └──────┬───────┘
      │                │
      └────────┬───────┘
               ▼
┌─────────────────────────────────────┐
│ Step 4: Update Character A's File  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Edit "Characters/A.md"              │
│ Add/modify relationship in section  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 5: Update Character B's File  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Edit "Characters/B.md"              │
│ Add/modify reciprocal relationship  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Update Relationships.md    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Edit "Relationships.md"             │
│ Add/modify bidirectional entry      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Update Timeline (if needed)│
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ If relationship has start/end dates:│
│ Add events to Timeline.md           │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 8: Verification Checklist     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ ✅ A's file updated                 │
│ ✅ B's file updated                 │
│ ✅ Relationships.md updated         │
│ ✅ Types are reciprocal             │
│ ✅ Timeline consistent              │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 9: Confirm with User           │
└─────────────────────────────────────┘
```

### Implementation Example

**User Request:** "Make Noran and Sora allies in Arc 2"

```bash
# Step 1: Read both files
Read "Characters/Noran Vu.md"
Read "Characters/Sora.md"

# Step 2: Check current state
# Neither file mentions the other
# Relationships.md doesn't have entry
# ✅ New relationship

# Step 3: Verify types
# ally ↔ ally = valid ✅

# Step 4: Update Noran's file
Edit "Characters/Noran Vu.md"
# Add to Relationships section:
# - [[Sora]] - Fellow Kaijen, ally in Arc 2

# Step 5: Update Sora's file
Edit "Characters/Sora.md"
# Add to Relationships section:
# - [[Noran Vu]] - Fellow Kaijen, ally in Arc 2

# Step 6: Update Relationships.md
Edit "Relationships.md"
# Add bidirectional entry

# Step 7: Timeline (if dates known)
# Add "Noran meets Sora" event if date established

# Step 8: Verify checklist
# All boxes checked ✅

# Step 9: Confirm
```

**Response:**
```markdown
✅ Relationship established: Noran Vu ↔ Sora (Allies, Arc 2)

**Files Updated:**
- Characters/Noran Vu.md: Added Sora to Relationships section
- Characters/Sora.md: Added Noran to Relationships section
- Relationships.md: Added bidirectional entry

**Verification:**
✅ Bidirectional (both files updated)
✅ Reciprocal types (ally ↔ ally)
✅ Timeline placement (Arc 2)
```

---

## Timeline Update Workflow

**When:** Adding events to chronology or updating character ages

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ Event to add to timeline            │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Gather Event Details       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Identify:                           │
│ - Event description                 │
│ - Characters involved               │
│ - Date/Age/Arc placement            │
│ - Type (birth, death, meeting, etc)│
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Read Related Files         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read "Timeline.md"                  │
│ Read character files (for ages)     │
│ Read story outlines (for context)   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Verify Age Math             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ For each character:                 │
│ - Birth year: [X]                   │
│ - Event year: [Y]                   │
│ - Calculate: Age = Y - X            │
│ - Verify matches character file     │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Math correct?│
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Continue   │  │ Flag         │
│            │  │ contradiction│
└─────┬──────┘  │ Resolve first│
      │         └──────┬───────┘
      │                │
      └────────┬───────┘
               ▼
┌─────────────────────────────────────┐
│ Step 4: Check Chronological Order  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Does event sequence make sense?     │
│ - Character exists at this time?    │
│ - No impossible orderings?          │
│ - No overlapping contradictions?    │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Valid order? │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Continue   │  │ Flag & fix   │
└─────┬──────┘  └──────┬───────┘
      │                │
      └────────┬───────┘
               ▼
┌─────────────────────────────────────┐
│ Step 5: Update Timeline.md          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Edit "Timeline.md"                  │
│ Add event in chronological position │
│ Include all character ages          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Update Character Files      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ For each involved character:        │
│ Edit character file if needed       │
│ (Add event mention, age reference)  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Update Story Files          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ If event is plot-relevant:          │
│ Update relevant arc outline         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 8: Verification                │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ ✅ Timeline.md updated              │
│ ✅ Age math verified                │
│ ✅ Character files updated          │
│ ✅ No chronological contradictions  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 9: Confirm with User           │
└─────────────────────────────────────┘
```

---

## Constraint Addition Workflow

**When:** User establishes new "never/always" rule

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ User states new constraint          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Capture User Message       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Record:                             │
│ - Exact user wording (verbatim)     │
│ - Timestamp                         │
│ - Context (what prompted it)        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Categorize Constraint      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Type:                               │
│ - Narrative (plot structure)        │
│ - Character (design principles)     │
│ - Worldbuilding (system mechanics)  │
│ - Tone (narrative voice)            │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Check for Conflicts        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read "CORE_PRINCIPLES.md"           │
│ Does new constraint conflict with   │
│ existing constraints?               │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Conflict?    │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ Flag to    │  │ Continue     │
│ user       │  │              │
│ Clarify    │  │              │
└────────────┘  └──────┬───────┘
                       │
                       ▼
┌─────────────────────────────────────┐
│ Step 4: Check Existing Content     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Grep vault for potential violations │
│ of new constraint                   │
└──────────────┬──────────────────────┘
               │
        ┌──────┴──────┐
        │Violations?  │
        └──────┬──────┘
               │
        ┌──────┴──────┐
        │YES          │NO
        ▼             ▼
┌────────────┐  ┌──────────────┐
│ List for   │  │ Continue     │
│ user review│  │              │
└─────┬──────┘  └──────┬───────┘
      │                │
      └────────┬───────┘
               ▼
┌─────────────────────────────────────┐
│ Step 5: Add to CORE_PRINCIPLES.md  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Edit "CORE_PRINCIPLES.md"           │
│ Add under appropriate category      │
│ Include:                            │
│ - Constraint text                   │
│ - Source (user message + timestamp) │
│ - Rationale                         │
│ - Examples (✅ compliant, ❌ violate)│
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Document in Session Summary│
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Add to session log:                 │
│ - User message (verbatim)           │
│ - Constraint added                  │
│ - Category                          │
│ - Status: Active                    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Confirm with User           │
└─────────────────────────────────────┘
```

---

## Contradiction Resolution Workflow

**When:** Files contain conflicting information

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ Contradiction detected              │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Document Contradiction     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Record:                             │
│ - Source A: [file + excerpt]        │
│ - Source B: [file + excerpt]        │
│ - Conflict point: [specific issue]  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Identify Impact             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ What other files affected?          │
│ - Timeline implications?            │
│ - Relationship implications?        │
│ - Plot implications?                │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Present to User             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ ⚠️ CONTRADICTION DETECTED            │
│                                     │
│ Source A: [details]                 │
│ Source B: [details]                 │
│                                     │
│ Which is canonical?                 │
│ - Option A: [implications]          │
│ - Option B: [implications]          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 4: User Decides                │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 5: Update All Files            │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Make canonical version official:    │
│ - Update conflicting file           │
│ - Update all related files          │
│ - Update Timeline if needed         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Verify Consistency          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Check: All files now consistent?    │
│ Run verification protocols          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Document Resolution         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Add to session summary:             │
│ - Contradiction found               │
│ - Resolution chosen                 │
│ - Files updated                     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 8: Confirm with User           │
└─────────────────────────────────────┘
```

---

## Session Summary Creation Workflow

**When:** After significant session (30+ min, major decisions)

### Step-by-Step Process

```
┌─────────────────────────────────────┐
│ Session ending / significant work   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 1: Review Session Activity    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Identify:                           │
│ - Important user messages           │
│ - Facts established                 │
│ - Constraints added                 │
│ - Relationships modified            │
│ - Timeline events                   │
│ - Files created/modified            │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 2: Use Template                │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Read "Templates/Session-Summary.md" │
│ Fill all required sections          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 3: Capture User Messages      │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Extract VERBATIM quotes:            │
│ - Creative direction statements     │
│ - Constraint declarations           │
│ - Character tone preferences        │
│ - Plot requirements                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 4: List Facts Established     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Create table:                       │
│ | Fact | Source Files | Verified |  │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 5: Document Open Questions    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ List all gaps identified:           │
│ - Unanswered questions              │
│ - TBD items                         │
│ - Incomplete relationships          │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 6: Record Verifications       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Document protocols executed:        │
│ - Which checklists run              │
│ - What files read                   │
│ - What was verified                 │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 7: Create Summary File        │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Write "_Sessions/YYYY-MM-DD-NNN.md" │
│ With all sections completed         │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│ Step 8: Confirm with User           │
└─────────────────────────────────────┘
```

---

## Quick Reference: Workflow Selection

| User Action | Workflow to Execute |
|-------------|---------------------|
| Starts new session | Session Initialization |
| Asks factual question | Query Response |
| Requests new character/plot/etc | Content Creation |
| Establishes relationship | Relationship Update |
| Mentions age/date/event | Timeline Update |
| States "never/always" rule | Constraint Addition |
| Files conflict | Contradiction Resolution |
| End of major session | Session Summary Creation |

---

**Last Updated:** 2026-01-12
**System Version:** 1.0
**Status:** Mandatory for all agents
