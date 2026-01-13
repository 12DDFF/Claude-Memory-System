# Customization Guide - Adapt System For Your Project

> **Complete guide to customizing the memory system for different project types**

---

## 🎯 Overview

The memory system is **project-agnostic** by design. This guide shows you how to adapt it for:
- Software development projects
- Story/worldbuilding projects
- Research/documentation projects
- Any other knowledge management

---

## 📝 Customization Checklist

### Must Customize (Required)

- [ ] **CORE_PRINCIPLES.md** - Your project constraints
- [ ] **_System/CONTROLLED_VOCABULARIES.md** - Your terminology
- [ ] **README.md** - Project name and description

### Should Customize (Recommended)

- [ ] **PROJECT_MAP.md** - Relationship format for your entities
- [ ] **PROJECT_TIMELINE.md** - Time tracking format (or delete if not needed)

### Usually Don't Need to Customize

- [ ] `_System/AGENT_INSTRUCTIONS.md` - Generic workflow
- [ ] `_System/VERIFICATION_PROTOCOLS.md` - Generic checklists
- [ ] `_System/ANTI_HALLUCINATION_SYSTEM.md` - Generic red flags
- [ ] `_System/CITATION_STANDARDS.md` - Generic citation rules

---

## 🔧 CONTROLLED_VOCABULARIES.md - By Project Type

This is the **most project-specific** file. Here's how to customize it:

### For Software Development Projects

```markdown
# CONTROLLED VOCABULARIES

## 1. RELATIONSHIP TYPES (Standardized List)

### Code Dependencies

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `depends_on` | `dependency_of` | Code dependency | ModuleA depends_on ModuleB |
| `imports` | `imported_by` | Import statement | ServiceA imports UtilityB |
| `calls` | `called_by` | Function call | FunctionA calls FunctionB |
| `extends` | `extended_by` | Class inheritance | ClassA extends ClassB |
| `implements` | `implemented_by` | Interface implementation | ClassA implements InterfaceB |
| `uses` | `used_by` | General usage | ComponentA uses ServiceB |

**DON'T use:** requires, needs, leverages (use `depends_on`)

---

### Module Relationships

| Type | Reciprocal | Notes |
|------|-----------|-------|
| `part_of` | `contains` | Module hierarchy |
| `similar_to` | `similar_to` | Analogous modules |
| `replaces` | `replaced_by` | Deprecation |

---

## 2. STATUS TERMS (Standardized)

### Code Status
- `active` - Currently maintained
- `deprecated` - Scheduled for removal (specify version)
- `experimental` - Not stable, may change
- `legacy` - Old code, use new alternative
- `removed` - No longer exists

**DON'T use:** old, outdated, stable, beta (use standardized terms)

---

### API Status
- `public` - External API
- `internal` - Internal use only
- `private` - Class/module private

---

## 3. COMPONENT TAGS (Standardized)

### Type Tags
- `#service` - Backend service
- `#component` - Frontend component
- `#utility` - Utility/helper module
- `#api` - API endpoint
- `#model` - Data model
- `#controller` - Controller layer
- `#middleware` - Middleware function

**DON'T use:** #helper, #lib, #widget (use standardized terms)

---

### Status Tags
- `#active` - Currently maintained
- `#deprecated` - Being phased out
- `#experimental` - Unstable

---

### Layer Tags
- `#frontend` - Client-side code
- `#backend` - Server-side code
- `#database` - Data layer
- `#infrastructure` - Infrastructure code

---

## 4. EVENT TYPES (Version History)

- `#created` - New module/file created
- `#refactored` - Major restructuring
- `#deprecated` - Marked for removal
- `#removed` - Deleted
- `#breaking-change` - API change breaks compatibility
- `#bug-fix` - Bug resolved
- `#feature` - New feature added

**DON'T use:** #added, #changed, #deleted (use standardized terms)
```

---

### For Story/Worldbuilding Projects

```markdown
# CONTROLLED VOCABULARIES

## 1. RELATIONSHIP TYPES (Standardized List)

### Alliance Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `ally` | `ally` | Symmetric, working together | A ally B |
| `friend` | `friend` | Symmetric, personal bond | A friend B |
| `comrade` | `comrade` | Symmetric, shared cause | A comrade B |
| `mentor_of` | `mentored_by` | Teacher/guide | A mentor_of B |

**DON'T use:** companion, partner, teammate (use standardized terms)

---

### Opposition Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `enemy` | `enemy` | Symmetric, active opposition | A enemy B |
| `rival` | `rival` | Symmetric, competitive | A rival B |
| `antagonist_to` | `opposed_by` | Asymmetric, story role | A antagonist_to B |

**DON'T use:** opponent, adversary, foe (use `enemy`)

---

### Special Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `killer_of` | `killed_by` | Ended life | A killer_of B |
| `rescuer_of` | `rescued_by` | Saved life | A rescuer_of B |
| `betrayer_of` | `betrayed_by` | Broken trust | A betrayer_of B |

---

## 2. RELATIONSHIP EVOLUTION TRACKING

### Evolution Event Types

| Event Type | When To Use |
|------------|-------------|
| `first_meeting` | Characters meet for first time |
| `alliance_formed` | Become allies/friends |
| `betrayal` | Trust broken |
| `reconciliation` | Enemies become allies again |
| `death_of_one` | One character dies |

**DON'T create new event types** - use these standard terms

---

## 3. CHARACTER TAGS (Standardized)

### Role Tags
- `#protagonist` - Main character(s)
- `#antagonist` - Opposes protagonist
- `#ally` - Supports protagonist
- `#mentor` - Teacher/guide figure
- `#neutral` - No clear allegiance

**DON'T use:** #hero, #villain, #friend (use standardized terms)

---

### Status Tags
- `#alive` - Currently living
- `#deceased` - Dead (use with arc: `#deceased-arc1`)
- `#missing` - Whereabouts unknown
- `#transformed` - Changed form/state

**DON'T use:** #dead, #killed, #gone (use `#deceased`)

---

### Arc Tags
- `#arc1`, `#arc2`, `#arc3`, etc.

---

### Importance Tags
- `#core` - Central to main plot
- `#major` - Significant recurring character
- `#minor` - Supporting character
- `#cameo` - Brief appearance

---

## 4. EVENT TAGS (Standardized)

### Character Events
- `#birth` - Character born
- `#death` - Character dies
- `#awakening` - Power/ability awakens
- `#transformation` - Character changes

### Relationship Events
- `#meeting` - First meeting
- `#alliance` - Alliance formed
- `#betrayal` - Trust broken
- `#reconciliation` - Relationship repaired

### Combat Events
- `#battle` - Large-scale combat
- `#duel` - One-on-one fight

**DON'T use:** #fight, #killed (use standardized terms)
```

---

### For Research/Documentation Projects

```markdown
# CONTROLLED VOCABULARIES

## 1. RELATIONSHIP TYPES (Standardized List)

### Document Relationships

| Type | Reciprocal | Notes | Example |
|------|-----------|-------|---------|
| `references` | `referenced_by` | Citation | DocA references DocB |
| `explains` | `explained_in` | Concept explanation | ConceptA explained_in DocB |
| `prerequisite_for` | `requires` | Learning order | DocA prerequisite_for DocB |
| `contradicts` | `contradicts` | Conflicting information | SourceA contradicts SourceB |
| `supports` | `supported_by` | Evidence | ClaimA supported_by SourceB |

**DON'T use:** cites, mentions, related-to (use standardized terms)

---

### Concept Relationships

| Type | Reciprocal | Notes |
|------|-----------|-------|
| `part_of` | `contains` | Hierarchical |
| `similar_to` | `similar_to` | Analogous concepts |
| `opposite_of` | `opposite_of` | Contrasting concepts |

---

## 2. STATUS TERMS (Standardized)

### Document Status
- `draft` - Work in progress
- `review` - Under review
- `published` - Finalized
- `archived` - No longer current
- `deprecated` - Superseded by newer doc

**DON'T use:** wip, final, old (use standardized terms)

---

### Fact Status
- `verified` - Cross-checked with sources
- `unverified` - Needs verification
- `disputed` - Contradicting sources
- `outdated` - No longer accurate

---

## 3. DOCUMENT TAGS (Standardized)

### Type Tags
- `#article` - Long-form article
- `#note` - Short note/memo
- `#reference` - Reference material
- `#guide` - How-to guide
- `#research` - Research findings

---

### Topic Tags
- `#{{domain}}` - Subject area (customize)
- `#literature-review` - Survey of sources
- `#methodology` - Methods/process
- `#findings` - Results/conclusions

---

## 4. CITATION TYPES

- `#primary-source` - Original research/data
- `#secondary-source` - Analysis of primary sources
- `#tertiary-source` - Summary/compilation

**DON'T use:** #source, #reference (use specific citation type)
```

---

## 📋 CORE_PRINCIPLES.md - By Project Type

### For Software Projects

```markdown
# CORE PRINCIPLES

## 1. Project Type & Purpose

**Project Type:** software

**Primary Purpose:** [Your project purpose]

**Tech Stack:** [Languages, frameworks, tools]

---

## 2. Technical Constraints

### Never Do:
❌ **No eval() usage**
- **Rule:** "Never use eval() or Function() constructor"
- **Reason:** Security vulnerability (code injection)
- **Alternative:** Use JSON.parse() for JSON, switch/case for conditionals

❌ **No direct DOM manipulation in React**
- **Rule:** "Never use document.querySelector in React components"
- **Reason:** Breaks React's virtual DOM
- **Alternative:** Use refs or state management

### Always Do:
✅ **Always validate user input**
- **Rule:** "Validate ALL user input on backend"
- **Example:** Use Zod/Joi schemas for validation

✅ **Always write tests for new features**
- **Rule:** "Minimum 80% code coverage"
- **Example:** Unit tests + integration tests

---

## 3. Architecture Constraints

**Must follow:**

1. **Layered architecture**
   - Controller → Service → Repository → Database
   - Never skip layers

2. **Dependency injection**
   - Use constructor injection
   - No global state

3. **Single Responsibility Principle**
   - One class = one responsibility

---

## 4. Naming Conventions

- **Files:** `kebab-case.ts`
- **Classes:** `PascalCase`
- **Functions:** `camelCase`
- **Constants:** `UPPER_SNAKE_CASE`
- **Interfaces:** `IInterfaceName` or `InterfaceName`

---

## 5. Code Style

- **Indentation:** 2 spaces
- **Line length:** Max 100 characters
- **Quotes:** Single quotes for strings
- **Semicolons:** Always use
- **Trailing commas:** Always in multi-line

---

## 6. Testing Constraints

- **Coverage:** Minimum 80%
- **Test files:** `__tests__/filename.test.ts`
- **Mock external services:** Always

---

## 7. Dependency Constraints

### Allowed:
✅ React 18+ - Modern React with hooks
✅ TypeScript - Type safety required
✅ Express - Backend framework

### Forbidden:
❌ jQuery - Use vanilla JS or React
❌ Moment.js - Use date-fns or Day.js (smaller bundle)

---

## 8. Security Constraints

❌ **NEVER:**
- Store API keys in code (use env variables)
- Use MD5 for passwords (use bcrypt)
- Trust user input without validation

✅ **ALWAYS:**
- Sanitize HTML input (XSS prevention)
- Use parameterized queries (SQL injection prevention)
- Implement rate limiting on APIs

---

## 9. Performance Constraints

- **API response time:** < 200ms (p95)
- **Bundle size:** < 500KB (initial load)
- **Database queries:** < 3 per request (avoid N+1)
```

---

### For Story Projects

```markdown
# CORE PRINCIPLES

## 1. Project Type & Purpose

**Project Type:** story

**Genre:** [Fantasy / Sci-fi / etc]

**Target Audience:** [YA / Adult / etc]

**Length:** [Number of arcs, estimated chapters]

---

## 2. Narrative Constraints

### Never Do:
❌ **No death for shock value**
- **Rule:** "Never kill characters purely for shock"
- **Reason:** Undermines emotional investment
- **Alternative:** Deaths must serve character arcs or themes

❌ **No deus ex machina**
- **Rule:** "No convenient solutions appearing from nowhere"
- **Reason:** Undermines established stakes
- **Alternative:** Foreshadow solutions, establish capabilities early

### Always Do:
✅ **Antagonists have sympathetic motivations**
- **Rule:** "All major antagonists must have understandable goals"
- **Example:** Deep government believes they're saving society

✅ **Consequences persist**
- **Rule:** "Actions have lasting impact, not reset each arc"
- **Example:** Deaths affect characters permanently

---

## 3. Character Constraints

### Powers/Abilities:
❌ NOT hereditary (except Hollow lineage bloodline)
❌ Cannot be copied or stolen
✅ Awaken at emotional triggers
✅ Evolve through use and understanding

### Character Deaths:
- Must serve narrative purpose
- Must impact remaining characters
- Must be foreshadowed (no sudden deaths)

---

## 4. World Rules

### Magic System (The Kaiwu):
- Abilities are soul-based, not learned
- One ability per person
- Cannot be transferred or copied
- Hollow (Noran's power) is unique exception

### Technology Level:
- Medieval-ish with some anachronisms
- No modern firearms
- Swords/bladed weapons primary

---

## 5. Tone Constraints

**Target tone:**
- Tragic but not grimdark
- Hopeful despite darkness
- Character-driven emotional core

**Avoid:**
- Excessive gore descriptions
- Nihilistic messaging
- Shock value violence

---

## 6. Timeline Rules

- Track character ages meticulously
- Age = Event Year - Birth Year
- Show math in Timeline.md
- Flag contradictions immediately
```

---

### For Research Projects

```markdown
# CORE_PRINCIPLES

## 1. Project Type & Purpose

**Project Type:** research

**Research Area:** [Your field]

**Primary Goal:** [What you're researching]

**Methodology:** [Qualitative / Quantitative / Mixed]

---

## 2. Citation Constraints

### Never Do:
❌ **No uncited claims**
- **Rule:** "Every factual claim must have source"
- **Alternative:** Use [Source, Year] format

❌ **No cherry-picking data**
- **Rule:** "Report contradicting findings"
- **Reason:** Academic honesty

### Always Do:
✅ **Distinguish primary/secondary sources**
- **Rule:** "Tag all sources with type"
- **Example:** `#primary-source` vs `#secondary-source`

✅ **Track source credibility**
- **Rule:** "Note journal impact factor, study size, etc"

---

## 3. Evidence Standards

### What counts as evidence:
- Peer-reviewed journals ✅
- Preprints ⚠️ (note: not peer-reviewed)
- Blog posts ❌ (not academic source)
- News articles ⚠️ (verify claims)

### Minimum requirements:
- 3+ sources for major claims
- Recent sources (< 5 years for most fields)
- Diverse perspectives (not single lab)

---

## 4. Terminology Standards

- Use field-standard definitions
- Define jargon on first use
- Maintain glossary in PROJECT_MAP

---

## 5. Note-Taking Rules

- Always record: Title, Authors, Year, DOI/URL
- Quote exactly (use "quote" for direct quotes)
- Paraphrase clearly (don't plagiarize)
- Note personal interpretations separately
```

---

## 🎯 PROJECT_MAP.md - Customization

### For Software Projects (Dependencies)

```markdown
# PROJECT MAP

## Module Dependencies

### AuthService ↔ UserDatabase (depends_on)

```yaml
relationship_id: auth-service-user-db-001
status: active
type: depends_on / dependency_of

entity_a:
  name: AuthService
  type: service
  file: src/services/AuthService.ts
  description: "Depends on UserDatabase for credential verification"

entity_b:
  name: UserDatabase
  type: database-layer
  file: src/db/UserDatabase.ts
  description: "Provides user data to AuthService"

verification:
  bidirectional: true
  last_verified: 2026-01-12
```

### API Endpoints using Services

```yaml
relationship_id: login-endpoint-auth-service-001
status: active
type: calls / called_by

entity_a:
  name: LoginEndpoint
  type: api
  file: src/api/auth/login.ts
  description: "Calls AuthService.authenticate()"

entity_b:
  name: AuthService
  type: service
  file: src/services/AuthService.ts
  description: "Provides authentication logic"
```
```

---

### For Story Projects (Character Relationships)

```markdown
# PROJECT MAP

## Character Relationships

### Noran Vu ↔ Ren (mentor_of / mentored_by)

```yaml
relationship_id: ren-noran-001
status: ended_by_death
timeline:
  start:
    noran_age: 6
  end:
    event: "Ren's death protecting Noran"
    noran_age: 13

entity_a:
  name: Ren
  type: character
  file: Characters/Ren.md
  description: "Mentor and father figure to Noran"

entity_b:
  name: Noran Vu
  type: character
  file: Characters/Noran Vu.md
  description: "Orphan raised and trained by Ren"

evolution_history:
  - phase: 1
    period: "Age 6-13"
    type: mentor_of / mentored_by
    description: "Ren found Noran after massacre, raised him"

verification:
  bidirectional: true
  last_verified: 2026-01-12
```
```

---

## 🎨 Summary: Customization Priorities

### High Priority (Do Immediately)

1. **CONTROLLED_VOCABULARIES.md**
   - Define relationship types for your project
   - Define status terms
   - Define entity tags
   - Remove irrelevant sections

2. **CORE_PRINCIPLES.md**
   - Add your project constraints
   - Remove template placeholders
   - Be specific (not vague)

### Medium Priority (Do Soon)

3. **PROJECT_MAP.md**
   - Choose relationship format
   - Add first few relationships to test

4. **README.md**
   - Add project name
   - Add description

### Low Priority (Optional)

5. **PROJECT_TIMELINE.md**
   - Customize format OR delete if not needed

6. **Templates/**
   - Create entity templates if needed

---

## ✅ Customization Checklist

**Your system is properly customized when:**

- [ ] CONTROLLED_VOCABULARIES has terms specific to your project type
- [ ] CORE_PRINCIPLES has real constraints (no `{{placeholders}}`)
- [ ] PROJECT_MAP format matches your entity types
- [ ] README has your project name and description
- [ ] Agent can read system and cite CORE_PRINCIPLES
- [ ] Agent uses terms from CONTROLLED_VOCABULARIES (not variations)
- [ ] Relationships update bidirectionally
- [ ] System prevents hallucination for your project

---

**Time estimate:**
- Software project: 30-60 minutes
- Story project: 45-90 minutes
- Research project: 30-60 minutes

**The more specific your customization, the better the system works!**
