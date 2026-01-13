---
type: system_standard
priority: critical
purpose: prevent_tag_and_relationship_drift
last_updated: 2026-01-12
---

# CONTROLLED VOCABULARIES

> **Purpose:** Standardized terms for tags, relationships, and event types. ONLY use terms from this file to prevent inconsistency.
>
> **For Agents:** Before creating tags or relationships, CHECK THIS FILE. Use exact terms listed here.

---

## Why Controlled Vocabularies Matter

**Without standards:**
- ❌ `#death-by-enemy` vs `#killed-by-opponent` vs `#enemy-death`
- ❌ "enemy" vs "antagonist" vs "opponent" (same meaning, different words)
- ❌ "ally" vs "friend" vs "companion" (subtle differences, inconsistent use)

**With standards:**
- ✅ ONLY `#enemy` (one term for the concept)
- ✅ ONLY `enemy` relationship type (standardized)
- ✅ Evolution tracked: `ally → enemy` with date and reason

---

## 1. RELATIONSHIP TYPES (Standardized List)

### Core Principle: ONE TERM PER CONCEPT

**Use these EXACT terms. Do not create variations.**

### Family Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `parent_of` | `child_of` | Biological or adoptive | A parent_of B, B child_of A |
| `sibling_of` | `sibling_of` | Symmetric | A sibling_of B, B sibling_of A |
| `spouse_of` | `spouse_of` | Married or equivalent | A spouse_of B, B spouse_of A |

**DON'T use:** father/mother (too specific), brother/sister (use sibling_of + note gender in description)

---

### Mentorship Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `mentor_of` | `mentored_by` | Teaching/guidance role | Ren mentor_of Noran |
| `trains` | `trained_by` | Combat/skill training | Ren trains Noran |
| `protector_of` | `protected_by` | Guardian role | Ren protector_of Noran |

**DON'T use:** teacher/student, master/apprentice, guardian (use standardized terms above)

---

### Alliance Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `ally` | `ally` | Symmetric, working together | A ally B |
| `friend` | `friend` | Symmetric, personal bond | A friend B |
| `comrade` | `comrade` | Symmetric, shared cause | A comrade B |
| `partner` | `partner` | Symmetric, equal collaboration | A partner B |

**Distinction:**
- `ally` = strategic alliance (may not be friends personally)
- `friend` = personal emotional bond
- `comrade` = shared struggle/faction membership
- `partner` = equal collaboration (business/mission)

**DON'T use:** companion, teammate, sidekick (use standardized terms)

---

### Opposition Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `enemy` | `enemy` | Symmetric, active opposition | Kai enemy Ren |
| `rival` | `rival` | Symmetric, competitive | A rival B |
| `antagonist_to` | `opposed_by` | Asymmetric, story role | Kai antagonist_to Noran |

**Distinction:**
- `enemy` = active hostility, will fight/harm
- `rival` = competitive but may have respect
- `antagonist_to` = narrative role (one opposes the other's goals)

**DON'T use:** opponent, adversary, foe (use `enemy`)

---

### Hierarchical Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `leader_of` | `led_by` | Commands/leads | A leader_of B |
| `superior_of` | `subordinate_to` | Rank hierarchy | A superior_of B |
| `employer_of` | `employed_by` | Work relationship | A employer_of B |

**DON'T use:** boss/underling, commander/soldier (use standardized terms)

---

### Romantic Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `lover_of` | `lover_of` | Symmetric, romantic | A lover_of B |
| `attracted_to` | `attracted_to` | Can be asymmetric | A attracted_to B (B may not reciprocate) |
| `former_lover_of` | `former_lover_of` | Past romance | A former_lover_of B |

**DON'T use:** boyfriend/girlfriend, romantic interest (use standardized terms)

---

### Special Status Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `rescuer_of` | `rescued_by` | Saved life | Yoru rescuer_of Noran |
| `killer_of` | `killed_by` | Ended life | Kai killer_of Ren |
| `betrayer_of` | `betrayed_by` | Broken trust | A betrayer_of B |
| `owes_debt_to` | `owed_debt_by` | Life debt, obligation | Noran owes_debt_to Yoru |

**DON'T use:** savior, murderer, traitor (use standardized terms)

---

### Neutral/Ambiguous Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `knows` | `knows` | Symmetric, aware of | A knows B |
| `aware_of` | `aware_of` | Symmetric, has info | A aware_of B |
| `stranger_to` | `stranger_to` | Symmetric, unknown | A stranger_to B |

**Use when:** Relationship exists but nature unclear

---

## 2. RELATIONSHIP EVOLUTION TRACKING

### Standard Format for Evolving Relationships

**When relationship changes, use this structure:**

```yaml
relationship_id: character-a-character-b-001
evolution_history:
  - phase: 1
    period: "Arc 1, Age 6-10"
    type: stranger_to / stranger_to
    status: complete
    description: "Had not met"

  - phase: 2
    period: "Arc 2, Age 13-15"
    type: ally / ally
    status: complete
    description: "Fought together, became friends"
    event: "Meeting at [Event]"

  - phase: 3
    period: "Arc 3, Age 16+"
    type: enemy / enemy
    status: active
    description: "Betrayal caused rift"
    event: "Betrayal at [Event]"
    reason: "[Why relationship changed]"

current_relationship:
  type: enemy / enemy
  as_of: "Arc 3, Age 16"
```

### Evolution Event Types

**Use these EXACT terms:**

| Event Type | When To Use | Example |
|------------|-------------|---------|
| `first_meeting` | Characters meet for first time | A and B meet at festival |
| `alliance_formed` | Become allies/friends | A and B team up |
| `betrayal` | Trust broken | A betrays B |
| `reconciliation` | Enemies become allies again | A and B forgive |
| `rivalry_begins` | Competitive relationship starts | A and B compete |
| `death_of_one` | One character dies | A kills B |
| `separation` | Physically separated | A and B part ways |
| `revelation` | Secret revealed changes relationship | A learns B's truth |

**DON'T create new event types** - use these standard terms

---

## 3. CHARACTER TAGS (Standardized Taxonomy)

### Core Tags (ALWAYS Use These)

**Character Type (Pick ONE):**
- `#character` - Base tag for ALL character files

**Role Tags (Can have multiple):**
- `#protagonist` - Main character(s)
- `#antagonist` - Opposes protagonist
- `#ally` - Supports protagonist
- `#mentor` - Teacher/guide figure
- `#neutral` - No clear allegiance

**Status Tags (Pick ONE):**
- `#alive` - Currently living
- `#deceased` - Dead (use with arc tag: `#deceased-arc1`)
- `#missing` - Whereabouts unknown
- `#transformed` - Changed form/state

**Arc Tags (Use all applicable):**
- `#arc1`, `#arc2`, `#arc3`, `#arc4`, `#arc5`, `#arc6`

**Importance Tags (Pick ONE):**
- `#core` - Central to main plot
- `#major` - Significant recurring character
- `#minor` - Supporting character
- `#cameo` - Brief appearance

---

### DON'T Create These Tag Variations

❌ **Role variations:**
- `#main-character` → Use `#protagonist`
- `#villain` → Use `#antagonist`
- `#enemy` → Use `#antagonist` for role, relationship for connection
- `#friend` → Use `#ally` for role, relationship for connection
- `#hero` → Use `#protagonist`

❌ **Status variations:**
- `#dead` → Use `#deceased`
- `#killed` → Use `#deceased` + note killer in relationships
- `#died` → Use `#deceased`
- `#gone` → Use `#missing` or `#deceased`

❌ **Arc variations:**
- `#first-arc` → Use `#arc1`
- `#arc-1` → Use `#arc1`
- `#arcone` → Use `#arc1`

---

## 4. EVENT TAGS (Standardized)

### Event Type Tags

**Use these EXACT terms:**

**Character Events:**
- `#birth` - Character born
- `#death` - Character dies
- `#awakening` - Power/ability awakens
- `#transformation` - Character fundamentally changes

**Relationship Events:**
- `#meeting` - First meeting
- `#alliance` - Alliance formed
- `#betrayal` - Trust broken
- `#reconciliation` - Relationship repaired

**Combat Events:**
- `#battle` - Large-scale combat
- `#duel` - One-on-one fight
- `#ambush` - Surprise attack
- `#siege` - Prolonged assault

**Plot Events:**
- `#revelation` - Truth revealed
- `#discovery` - Something found
- `#escape` - Flight from danger
- `#capture` - Character imprisoned

**DON'T use:** fight (use `#battle` or `#duel`), killed (use `#death`), learned (use `#revelation`)

---

## 5. STATUS TERMS (Standardized)

### Relationship Status

**Use ONLY these terms:**

- `active` - Currently ongoing
- `ended_by_death` - One/both died
- `ended_by_betrayal` - Trust broken
- `ended_by_separation` - Physically apart
- `dormant` - Paused but could resume
- `evolving` - Currently changing
- `unknown` - Status unclear

**DON'T use:** finished, over, dead, gone, inactive (use standardized terms)

---

### Character Status

**Use ONLY these terms:**

- `alive` - Living
- `deceased` - Dead
- `missing` - Whereabouts unknown
- `captured` - Imprisoned
- `transformed` - No longer original form
- `unknown` - Status unclear

**DON'T use:** dead, killed, gone, lost (use standardized terms)

---

## 6. ENFORCEMENT SYSTEM

### Before Creating Any Tag

**Agent must:**
1. Read this file (CONTROLLED_VOCABULARIES.md)
2. Check if concept already has standard term
3. Use EXACT term from this file
4. If term doesn't exist: FLAG to user for decision

**DO NOT create variations spontaneously**

---

### Before Creating Any Relationship

**Agent must:**
1. Read this file (relationship types section)
2. Select appropriate type from standardized list
3. Ensure reciprocal type matches (mentor_of ↔ mentored_by)
4. Use evolution tracking format if relationship changes

---

### Tag Validation Script (Conceptual)

```bash
# Check for non-standard tags
grep -r "#" Characters/ Story/ World/ |
  grep -v -f allowed_tags.txt |
  echo "WARNING: Non-standard tags found"

# Allowed tags file contains ONLY:
# #character, #protagonist, #antagonist, #ally, #mentor
# #alive, #deceased, #missing, #transformed
# #arc1, #arc2, #arc3, #arc4, #arc5, #arc6
# #core, #major, #minor, #cameo
```

---

## 7. ADDING NEW TERMS (Controlled Process)

### When Standard Term Doesn't Exist

**If you need a concept not in this file:**

1. **Check if existing term covers it:**
   - "Rival who becomes friend" → Use `rival` (phase 1) → `friend` (phase 2)
   - "Temporary ally" → Use `ally` with time-limited status

2. **If truly new concept needed:**
   - Ask user: "Should we add new relationship type '[term]' to controlled vocabulary?"
   - User approves → Add to this file
   - User rejects → Use closest existing term

3. **Document decision:**
   - Add to this file under appropriate section
   - Note reciprocal term
   - Provide usage example
   - Update session summary

---

### Terms Awaiting Approval

**Proposed additions (not yet approved):**

| Term | Reciprocal | Reason | Status |
|------|-----------|--------|--------|
| - | - | - | - |

*This section populated as new terms are proposed*

---

## 8. MIGRATION GUIDE

### If Existing Files Use Non-Standard Terms

**Cleanup process:**

1. **Identify non-standard tags:**
   ```bash
   grep "#" *.md | grep -v "arc[1-6]" | grep -v "protagonist"
   # etc.
   ```

2. **Map to standard terms:**
   - `#villain` → `#antagonist`
   - `#dead` → `#deceased`
   - `#friend` → `#ally` (or relationship: `friend`)

3. **Update all files:**
   - Find and replace with standard terms
   - Document in session summary

4. **Verify consistency:**
   - Check all files use only standard terms
   - Update Relationships.md
   - Update Timeline.md

---

## 9. QUICK REFERENCE CARD

### Most Common Terms

**Relationships:**
- Positive: `ally`, `friend`, `mentor_of/mentored_by`
- Negative: `enemy`, `rival`, `antagonist_to/opposed_by`
- Neutral: `knows`, `aware_of`
- Special: `rescuer_of/rescued_by`, `killer_of/killed_by`

**Tags:**
- Role: `#protagonist`, `#antagonist`, `#ally`, `#mentor`
- Status: `#alive`, `#deceased`, `#missing`
- Arc: `#arc1` through `#arc6`
- Importance: `#core`, `#major`, `#minor`

**Evolution Events:**
- `first_meeting`, `alliance_formed`, `betrayal`, `reconciliation`, `death_of_one`

---

## 10. EXAMPLES

### Example 1: Enemy Becomes Friend

**CORRECT:**
```yaml
relationship_id: character-a-character-b-001
evolution_history:
  - phase: 1
    period: "Arc 2"
    type: enemy / enemy
    description: "Fought as enemies"

  - phase: 2
    period: "Arc 3"
    type: ally / ally
    description: "Common enemy united them"
    event: "alliance_formed"
    reason: "Realized deep government is real threat"

  - phase: 3
    period: "Arc 4+"
    type: friend / friend
    description: "Grew closer through battles"
    event: "reconciliation"

current_relationship:
  type: friend / friend
  as_of: "Arc 4"
```

**Tags in Character A's file:**
```markdown
**Tags:** #character #protagonist #arc2 #arc3 #arc4 #alive #core
```

**Relationship section in Character A's file:**
```markdown
## Relationships

### [[Character B]] - Friend (evolved from enemy)
- **Current:** Friend, close ally
- **History:**
  - Arc 2: Enemies (fought on opposite sides)
  - Arc 3: Became allies (common enemy)
  - Arc 4+: Friends (grew closer)
- **Evolution:** `enemy → ally → friend`
```

---

### Example 2: Ambiguous Relationship

**CORRECT:**
```yaml
relationship_id: character-x-character-y-001
current_relationship:
  type: knows / knows
  status: active
  description: "Have met but relationship unclear"
  note: "May become ally or enemy depending on Arc 3 events"
```

**Use `knows` when:**
- They've met but relationship undefined
- Could go either way
- More context needed

---

## 11. VALIDATION CHECKLIST

**Before committing any relationship or tag:**

- [ ] Is tag from controlled vocabulary list?
- [ ] Is relationship type from standardized list?
- [ ] Are reciprocal types correct (mentor ↔ mentee)?
- [ ] If relationship evolved, is history documented?
- [ ] Are status terms standardized?
- [ ] Did I avoid creating variations?

**If ANY box unchecked → FIX BEFORE PROCEEDING**

---

## Summary: ONE TERM PER CONCEPT

| Concept | Standard Term | DON'T Use |
|---------|---------------|-----------|
| Someone who fights you | `enemy` | opponent, adversary, foe |
| Someone who helps you | `ally` | companion, sidekick, helper |
| Someone who teaches you | `mentor_of/mentored_by` | teacher, master, sensei |
| Someone is dead | `#deceased` | #dead, #killed, #gone |
| Main character | `#protagonist` | #hero, #main-character, #mc |
| Bad guy | `#antagonist` | #villain, #bad-guy, #enemy |

**Memorize these. Use only these. Consistency = clarity.**

---

**Last Updated:** 2026-01-12
**Status:** ✅ Active Standard
**Compliance:** Mandatory for all agents
**Next Review:** When new concepts emerge
