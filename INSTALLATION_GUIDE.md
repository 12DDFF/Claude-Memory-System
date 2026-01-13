# Installation Guide - Step-by-Step

> **For Claude Code agents:** Follow these instructions exactly to replicate the memory system in any project from zero context.

---

## 📋 Prerequisites

**Before starting:**
- [ ] You have access to the target project directory
- [ ] You can create files and folders
- [ ] You understand the project type (coding, story, research, etc.)

---

## 🎯 Installation Steps

### Step 1: Create Folder Structure

Create these folders in project root:

```bash
mkdir -p _System
mkdir -p _Sessions
mkdir -p Templates
```

**Purpose:**
- `_System/` - System infrastructure files
- `_Sessions/` - Conversation summaries (auto-populated)
- `Templates/` - Content templates for creating new entities

---

### Step 2: Create Core System Files

Create these files in project root (use templates from this repository):

#### 2.1: `README.md` (Entry Point)

```markdown
# [Project Name]

**For Human Users:** [Your project description]

---

## 🤖 FOR CLAUDE CODE AGENTS - READ THIS FIRST

**If you are a Claude Code agent working in this project:**

### Mandatory Initialization (Do this NOW):

1. **Read the master instructions:**
   - [[_System/AGENT_INSTRUCTIONS]]
   - Contains complete system architecture and workflows

2. **Read project constraints:**
   - [[CORE_PRINCIPLES]]
   - Contains project rules you must never violate

3. **Check recent context** (if applicable):
   - Check `_Sessions/` for latest session summaries

4. **You're ready** - Follow workflows in AGENT_INSTRUCTIONS

---

### The Rule: Never Guess. Always Verify. Always Cite.

This project uses:
- ✅ Anti-hallucination system (verify before responding)
- ✅ Controlled vocabularies (standardized terminology)
- ✅ Bidirectional relationships (all connections verified)
- ✅ Citation requirements (source every factual claim)
- ✅ Context preservation (session summaries survive compaction)

---

### Quick Reference

**System Files:**
- [[_System/AGENT_INSTRUCTIONS]] ← Master guide
- [[_System/VERIFICATION_PROTOCOLS]] ← Checklists
- [[_System/CONTROLLED_VOCABULARIES]] ← Standard terms
- [[_System/ANTI_HALLUCINATION_SYSTEM]] ← Red flags

**Core Files:**
- [[CORE_PRINCIPLES]] ← Project constraints
- [[PROJECT_MAP]] ← Entity relationship map
- [[PROJECT_TIMELINE]] ← Chronology (optional)

---

**System Version:** 1.0.0
**Status:** ✅ Operational
```

**Customization needed:**
- Replace `[Project Name]` with actual project name
- Add your project description for humans

---

#### 2.2: `CORE_PRINCIPLES.md` (Project Constraints)

```markdown
---
type: project_constraints
priority: critical
purpose: single_source_of_truth_for_project_rules
last_updated: {{YYYY-MM-DD}}
---

# CORE PRINCIPLES

> **Purpose:** Project constraints and rules that agents must NEVER violate.
>
> **For Agents:** Read this file at EVERY session start. Check before making ANY suggestion.

---

## 1. Project Type & Purpose

**Project Type:** {{software / story / research / documentation / other}}

**Primary Purpose:**
{{What is this project for? What problem does it solve?}}

**Target Audience:**
{{Who is this for?}}

---

## 2. Technical Constraints (For Software Projects)

### Never Do:
❌ **Constraint:**
- **Rule:** "{{Never use X technology/pattern}}"
- **Reason:** {{Why this constraint exists}}
- **Alternative:** {{Use Y instead}}

❌ **Constraint:**
- **Rule:** "{{Never modify X without Y}}"
- **Reason:** {{Rationale}}

### Always Do:
✅ **Constraint:**
- **Rule:** "{{Always use X pattern for Y}}"
- **Reason:** {{Why}}
- **Example:** {{Code example or reference}}

---

## 3. Naming Conventions

### File Naming:
- **Pattern:** {{snake_case / camelCase / PascalCase / kebab-case}}
- **Example:** {{example_file_name.ext}}

### Function/Method Naming:
- **Pattern:** {{verbNoun / noun_verb}}
- **Example:** {{getUserData() / get_user_data()}}

### Variable Naming:
- **Pattern:** {{descriptive_name / shortAbbrev}}
- **Example:** {{userData / usr_data}}

---

## 4. Architecture Constraints

**Must follow these patterns:**

1. {{Architecture pattern 1}}
   - **Why:** {{Reason}}
   - **Example:** {{Reference}}

2. {{Architecture pattern 2}}
   - **Why:** {{Reason}}

---

## 5. Code Style Constraints

- **Indentation:** {{spaces / tabs}}, {{N}} width
- **Line length:** Max {{80 / 100 / 120}} characters
- **Comments:** {{When to comment, style}}
- **Documentation:** {{Requirements}}

---

## 6. Testing Constraints

- **Test coverage:** Minimum {{X%}}
- **Test files:** {{Location and naming pattern}}
- **Mock/stub policy:** {{When to use, when not to}}

---

## 7. Dependency Constraints

### Allowed:
✅ {{Library/framework name}} - {{Why allowed, version constraints}}

### Forbidden:
❌ {{Library/framework name}} - {{Why forbidden, alternative}}

---

## 8. Performance Constraints

- **Max response time:** {{N ms / seconds}}
- **Memory usage:** {{Limits}}
- **Database queries:** {{Per request limits}}

---

## 9. Security Constraints

❌ **NEVER:**
- Store secrets in code
- Use insecure {{X}} pattern
- {{Other security constraints}}

✅ **ALWAYS:**
- Validate all user input
- Use {{security pattern}}
- {{Other security requirements}}

---

## 10. Communication Constraints

### With User:
- Tone: {{Professional / Casual / Technical}}
- Explain {{complexity level}}
- Always {{show reasoning / be concise / etc}}

### In Code Comments:
- Style: {{Brief / Detailed / JavaDoc / etc}}
- Language: {{English / Other}}

---

## Meta Notes

**How to Use This File:**

**For Users:**
- Add new constraints as project evolves
- Update when decisions are made
- Keep constraints specific and justified

**For Agents:**
- Read at EVERY session start
- Check before EVERY suggestion
- If constraint seems wrong, ASK user (don't violate)
- If constraint is unclear, ASK for clarification

---

**Last Updated:** {{YYYY-MM-DD}}
**Review Frequency:** {{Monthly / When major decision made}}
**Status:** ✅ Active
```

**Customization needed:**
- Replace ALL `{{placeholders}}` with project-specific values
- Add project-specific constraints
- Remove sections not applicable to your project

---

#### 2.3: `PROJECT_MAP.md` (Entity Relationships)

```markdown
---
type: entity_relationship_map
priority: critical
purpose: single_source_of_truth_for_connections
last_updated: {{YYYY-MM-DD}}
---

# PROJECT MAP

> **Purpose:** Central map of all entities and their relationships.
>
> **For Agents:** When claiming relationship exists, verify it appears HERE and in BOTH entity files.

---

## How to Use This File

### For Software Projects:

**Entities** = Modules, Components, Classes, Services, APIs

**Relationships:**
- `depends_on` / `dependency_of`
- `imports` / `imported_by`
- `calls` / `called_by`
- `extends` / `extended_by`
- `implements` / `implemented_by`
- `uses` / `used_by`

### For Story Projects:

**Entities** = Characters, Factions, Locations

**Relationships:**
- `ally` / `ally`
- `enemy` / `enemy`
- `mentor_of` / `mentored_by`
- `member_of` / `has_member`

### For Documentation Projects:

**Entities** = Documents, Sections, Topics

**Relationships:**
- `references` / `referenced_by`
- `explains` / `explained_in`
- `prerequisite_for` / `requires`

---

## Relationship Format

```yaml
relationship_id: entity-a-entity-b-001
status: active / deprecated / removed
type: {{relationship_type}}

entity_a:
  name: {{Entity A name}}
  type: {{entity type}}  file: {{path/to/file.ext}}
  description: {{How A relates to B}}

entity_b:
  name: {{Entity B name}}
  type: {{entity type}}
  file: {{path/to/file.ext}}
  description: {{How B relates to A}}

verification:
  bidirectional: true
  last_verified: {{YYYY-MM-DD}}
  contradictions: none
```

---

## Active Relationships

### {{Entity A}} ↔ {{Entity B}} ({{Relationship Type}})

```yaml
relationship_id: {{id}}
status: active
type: {{depends_on / ally / references}}

entity_a:
  name: {{Name}}
  type: {{module / character / document}}
  file: {{path/to/file}}
  description: "{{Description}}"

entity_b:
  name: {{Name}}
  type: {{module / character / document}}
  file: {{path/to/file}}
  description: "{{Description}}"

verification:
  bidirectional: true
  last_verified: {{YYYY-MM-DD}}
```

---

## Relationship Groups

### {{Group Name}} (e.g., "Authentication System", "Core Modules")

**Members:**
- {{Entity 1}} - {{Role}}
- {{Entity 2}} - {{Role}}

**Internal Relationships:**
- {{Entity 1}} ↔ {{Entity 2}}: {{type}}

**External Relationships:**
- Group {{depends_on / allies_with}}: {{Other Group}}

---

## Quick Stats

- **Total Relationships:** {{N}}
- **Fully Verified:** {{N}}
- **Need Update:** {{N}}
- **Last Audit:** {{YYYY-MM-DD}}

---

**Status:** 🟡 Template - Populate as relationships are established
**Last Updated:** {{YYYY-MM-DD}}
```

**Customization needed:**
- Choose relationship types appropriate for your project
- Remove irrelevant sections
- Fill in actual relationships as project develops

---

#### 2.4: `PROJECT_TIMELINE.md` (Optional - For Time-Sensitive Projects)

```markdown
---
type: project_timeline
priority: medium
purpose: chronological_tracking
last_updated: {{YYYY-MM-DD}}
---

# PROJECT TIMELINE

> **Purpose:** Track when things happen in chronological order.
>
> **For Agents:** Use this to verify dates, sequence of events, version history.

---

## For Software Projects:

### Version History

**v1.0.0** ({{YYYY-MM-DD}})
- {{Major feature}}
- {{Major feature}}
- **Breaking changes:** {{Description}}

**v0.9.0** ({{YYYY-MM-DD}})
- {{Feature}}
- **Deprecated:** {{What deprecated}}

### Development Milestones

- **{{YYYY-MM-DD}}:** {{Milestone}} ({{Status}})
- **{{YYYY-MM-DD}}:** {{Milestone}} ({{Status}})

---

## For Story Projects:

### Era / Arc Boundaries

| Arc | Time Period | Key Events |
|-----|-------------|-----------|
| Arc 1 | {{Time period}} | {{Summary}} |
| Arc 2 | {{Time period}} | {{Summary}} |

### Detailed Timeline

**Event:** {{Event name}}
- **Date:** {{When}}
- **Entities:** {{Who/what involved}}
- **Impact:** {{What changed}}
- **Source:** {{File reference}}

---

## For Documentation Projects:

### Document Creation Timeline

- **{{YYYY-MM-DD}}:** {{Document}} created
- **{{YYYY-MM-DD}}:** {{Document}} major revision

---

**Status:** 🟡 Optional - Use if chronology matters
**Last Updated:** {{YYYY-MM-DD}}
```

**Customization needed:**
- Choose format appropriate for your project
- Remove if chronology doesn't matter
- Or delete this file entirely

---

### Step 3: Create System Files in `_System/`

Copy these templates from the repository to `_System/` folder:

1. **`AGENT_INSTRUCTIONS.md`** - Master guide (copy from template)
2. **`VERIFICATION_PROTOCOLS.md`** - Pre-flight checklists (copy from template)
3. **`ANTI_HALLUCINATION_SYSTEM.md`** - Red flag detection (copy from template)
4. **`CITATION_STANDARDS.md`** - Citation rules (copy from template)
5. **`CONTROLLED_VOCABULARIES.md`** - Standard terminology (customize heavily)
6. **`WORKFLOW_GUIDE.md`** - Step-by-step processes (copy from template)

**See `Templates_for_System/` folder for all templates**

**Important:** Most system files can be copied as-is. Only `CONTROLLED_VOCABULARIES.md` needs heavy customization for your project.

---

### Step 4: Customize CONTROLLED_VOCABULARIES.md

This is the MOST project-specific file. Adapt it for your project type:

**For Software Projects:**
```markdown
## Standard Terms

### Status Terms
- `active` - Currently maintained
- `deprecated` - Scheduled for removal
- `removed` - No longer exists
- `experimental` - Not stable

### Relationship Types
- `depends_on` / `dependency_of`
- `calls` / `called_by`
- `imports` / `imported_by`

### Component Types
- `#service` - Backend service
- `#component` - Frontend component
- `#utility` - Utility module
- `#api` - API endpoint
```

**For Story Projects:**
```markdown
## Standard Terms

### Relationship Types
- `ally` / `ally` - Working together
- `enemy` / `enemy` - Active opposition
- `mentor_of` / `mentored_by`

### Character Tags
- `#protagonist` - Main character
- `#antagonist` - Opposes protagonist
- `#ally` - Supports protagonist

### Status Terms
- `alive` - Currently living
- `deceased` - Dead
- `missing` - Whereabouts unknown
```

**See `CUSTOMIZATION_GUIDE.md` for complete examples**

---

### Step 5: Create Session Summary Template

In `Templates/Session-Summary-Template.md`:

```markdown
---
session_date: {{YYYY-MM-DD}}
session_number: {{NNN}}
duration: {{N}} minutes
status: complete
---

# Session Summary - {{YYYY-MM-DD}}

## Important User Messages (Verbatim)

- "{{timestamp}}" - User: "{{exact quote}}"
  - **Applied to:** [[{{File}}]]
  - **Status:** ✅ Completed

## Decisions Made

| Decision | Rationale | Affected Files |
|----------|-----------|----------------|
| {{What decided}} | {{Why}} | {{Files}} |

## Facts Established

| Fact | Source Files | Verified |
|------|-------------|----------|
| {{Fact}} | {{Files}} | ✅ |

## Action Items for Next Session

- [ ] {{Todo item}}
- [ ] {{Todo item}}

## Files Modified

- ✅ {{File path}} - {{What changed}}

## Constraints Added

- Added to CORE_PRINCIPLES.md: {{Constraint}}

---

**Next Session:** Agent should read this summary for context
```

---

### Step 6: Test the Installation

**Test checklist:**

1. **File structure complete:**
   ```bash
   ls -la _System/
   # Should show all 6 system files
   ```

2. **Core files exist:**
   ```bash
   ls -la | grep -E "(README|CORE_PRINCIPLES|PROJECT_MAP)"
   # Should show these files
   ```

3. **README has wikilinks:**
   ```bash
   grep "\[\[" README.md
   # Should show [[_System/AGENT_INSTRUCTIONS]] etc.
   ```

4. **CORE_PRINCIPLES customized:**
   ```bash
   grep "{{" CORE_PRINCIPLES.md | wc -l
   # Should be 0 (all placeholders replaced)
   ```

5. **Test with Claude Code:**
   - Open Claude Code in project directory
   - Say: "Read README and initialize with the memory system"
   - Agent should confirm it read the system files
   - Test a query: "What are the project constraints?"
   - Agent should cite CORE_PRINCIPLES.md

---

## 🎯 Post-Installation

### For Project Owners:

1. **Populate CORE_PRINCIPLES.md** with your actual constraints
2. **Customize CONTROLLED_VOCABULARIES.md** for your terminology
3. **Create first entity** (file/character/document) to test relationships
4. **Test bidirectional relationships** - create connection between two entities
5. **Verify citations** - ask agent factual questions, check if they cite sources

### For Claude Code Agents:

1. **Read README.md** at every session start
2. **Follow AGENT_INSTRUCTIONS.md** workflows
3. **Check CORE_PRINCIPLES.md** before suggestions
4. **Use CONTROLLED_VOCABULARIES.md** for all terminology
5. **Create session summary** after significant work (30+ min)

---

## 🔧 Troubleshooting Installation

### Issue: Files created but agent doesn't follow system

**Solution:**
- Check if README.md exists at project root
- Ensure agent reads README at session start
- Explicitly tell agent: "Initialize with the memory system"

### Issue: Agent can't find system files

**Solution:**
- Verify folder structure: `_System/` with 6 files
- Check file names match exactly (case-sensitive)
- Ensure no extra `.md.md` extensions

### Issue: Wikilinks not working in Obsidian

**Solution:**
- Use format: `[[_System/AGENT_INSTRUCTIONS]]` (no .md extension)
- Use forward slashes for folders: `[[folder/file]]`
- Ensure files actually exist at those paths

---

## 📊 Installation Verification

**Your installation is complete when:**

- [ ] All folders created (_System, _Sessions, Templates)
- [ ] README.md exists with wikilinks to system files
- [ ] CORE_PRINCIPLES.md exists and is customized (no {{placeholders}})
- [ ] PROJECT_MAP.md exists (can be empty initially)
- [ ] All 6 _System/ files exist
- [ ] CONTROLLED_VOCABULARIES.md customized for your project
- [ ] Session summary template exists
- [ ] Test successful: Agent reads README and cites CORE_PRINCIPLES

---

**Estimated Installation Time:**
- Automated (with script): 2-5 minutes
- Manual (following this guide): 15-30 minutes
- Customization: 15-45 minutes (depends on project complexity)

**Total:** ~30-80 minutes for complete setup

---

**Next Steps:** Read [SYSTEM_BLUEPRINT.md](SYSTEM_BLUEPRINT.md) for architecture details
