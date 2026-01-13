#!/usr/bin/env python3
"""
Claude Memory System Installer
Installs the complete memory & anti-hallucination system in any project

Usage:
    python install_memory_system.py /path/to/your/project
    python install_memory_system.py /path/to/your/project --project-type software
"""

import os
import sys
import shutil
from pathlib import Path
from datetime import datetime

VERSION = "1.0.0"

# Template content for core files (embedded)
TEMPLATES = {
    "readme_header": """# {project_name}

**For Human Users:** {project_description}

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

**System Version:** {version}
**Status:** ✅ Operational
""",

    "core_principles_header": """---
type: project_constraints
priority: critical
purpose: single_source_of_truth_for_project_rules
last_updated: {date}
---

# CORE PRINCIPLES

> **Purpose:** Project constraints and rules that agents must NEVER violate.
>
> **For Agents:** Read this file at EVERY session start. Check before making ANY suggestion.

---

## 1. Project Type & Purpose

**Project Type:** {project_type}

**Primary Purpose:**
{project_purpose}

**Target Audience:**
{target_audience}

---

## 2. Constraints

### Never Do:
❌ **Add your constraints here**
- **Rule:** "Never do X"
- **Reason:** Why this constraint exists
- **Alternative:** Use Y instead

### Always Do:
✅ **Add your constraints here**
- **Rule:** "Always do X"
- **Reason:** Why
- **Example:** Example or reference

---

## Meta Notes

**For Users:**
- Add new constraints as project evolves
- Keep constraints specific and justified

**For Agents:**
- Read at EVERY session start
- Check before EVERY suggestion
- If constraint seems wrong, ASK user

---

**Last Updated:** {date}
**Status:** ✅ Active
"""
}


def print_header():
    """Print installer header"""
    print("=" * 60)
    print(f"  Claude Memory System Installer v{VERSION}")
    print("  https://github.com/yourusername/claude-memory-system")
    print("=" * 60)
    print()


def get_project_info():
    """Get project information from user"""
    print("📝 Project Configuration")
    print("-" * 60)

    project_name = input("Project name: ").strip()
    if not project_name:
        project_name = "My Project"

    project_type = input("Project type (software/story/research/docs): ").strip().lower()
    if project_type not in ['software', 'story', 'research', 'docs']:
        project_type = "software"

    project_description = input("Brief description: ").strip()
    if not project_description:
        project_description = "Project description"

    project_purpose = input("Primary purpose: ").strip()
    if not project_purpose:
        project_purpose = "Purpose not yet defined"

    target_audience = input("Target audience: ").strip()
    if not target_audience:
        target_audience = "Target audience not yet defined"

    print()
    return {
        'name': project_name,
        'type': project_type,
        'description': project_description,
        'purpose': project_purpose,
        'audience': target_audience
    }


def create_folder_structure(target_dir):
    """Create required folder structure"""
    print("📁 Creating folder structure...")

    folders = [
        '_System',
        '_Sessions',
        'Templates'
    ]

    for folder in folders:
        path = os.path.join(target_dir, folder)
        os.makedirs(path, exist_ok=True)
        print(f"   ✓ Created {folder}/")

    print()


def copy_system_files(target_dir, script_dir):
    """Copy system template files"""
    print("📄 Copying system files...")

    system_files = [
        'AGENT_INSTRUCTIONS.md',
        'VERIFICATION_PROTOCOLS.md',
        'ANTI_HALLUCINATION_SYSTEM.md',
        'CITATION_STANDARDS.md',
        'CONTROLLED_VOCABULARIES.md',
        'WORKFLOW_GUIDE.md'
    ]

    templates_dir = os.path.join(script_dir, 'Templates_for_System')
    target_system_dir = os.path.join(target_dir, '_System')

    for filename in system_files:
        source = os.path.join(templates_dir, filename)
        destination = os.path.join(target_system_dir, filename)

        if os.path.exists(source):
            shutil.copy2(source, destination)
            print(f"   ✓ Copied {filename}")
        else:
            print(f"   ⚠ Missing template: {filename}")

    print()


def create_core_files(target_dir, project_info):
    """Create customized core files"""
    print("✏️  Creating core files...")

    date = datetime.now().strftime("%Y-%m-%d")

    # Create README.md
    readme_content = TEMPLATES['readme_header'].format(
        project_name=project_info['name'],
        project_description=project_info['description'],
        version=VERSION
    )

    with open(os.path.join(target_dir, 'README.md'), 'w') as f:
        f.write(readme_content)
    print("   ✓ Created README.md")

    # Create CORE_PRINCIPLES.md
    core_content = TEMPLATES['core_principles_header'].format(
        date=date,
        project_type=project_info['type'],
        project_purpose=project_info['purpose'],
        target_audience=project_info['audience']
    )

    with open(os.path.join(target_dir, 'CORE_PRINCIPLES.md'), 'w') as f:
        f.write(core_content)
    print("   ✓ Created CORE_PRINCIPLES.md")

    # Create PROJECT_MAP.md (template)
    project_map_template = f"""---
type: entity_relationship_map
priority: critical
purpose: single_source_of_truth_for_connections
last_updated: {date}
---

# PROJECT MAP

> **Purpose:** Central map of all entities and their relationships.
>
> **For Agents:** When claiming relationship exists, verify it appears HERE and in BOTH entity files.

---

## Active Relationships

(Relationships will be added here as the project develops)

---

**Status:** 🟡 Empty - Populate as relationships are established
**Last Updated:** {date}
"""

    with open(os.path.join(target_dir, 'PROJECT_MAP.md'), 'w') as f:
        f.write(project_map_template)
    print("   ✓ Created PROJECT_MAP.md")

    print()


def create_templates(target_dir):
    """Create content templates"""
    print("📋 Creating templates...")

    session_template = """---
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

## Files Modified

- ✅ {{File path}} - {{What changed}}

## Constraints Added

- Added to CORE_PRINCIPLES.md: {{Constraint}}

---

**Next Session:** Agent should read this summary for context
"""

    with open(os.path.join(target_dir, 'Templates', 'Session-Summary-Template.md'), 'w') as f:
        f.write(session_template)
    print("   ✓ Created Session-Summary-Template.md")

    print()


def print_next_steps():
    """Print next steps for user"""
    print()
    print("=" * 60)
    print("  ✅ Installation Complete!")
    print("=" * 60)
    print()
    print("📌 Next Steps:")
    print()
    print("1. Customize CORE_PRINCIPLES.md:")
    print("   - Add your project-specific constraints")
    print("   - Remove template placeholders")
    print()
    print("2. Customize _System/CONTROLLED_VOCABULARIES.md:")
    print("   - Define terminology for your project type")
    print("   - See examples in CUSTOMIZATION_GUIDE.md")
    print()
    print("3. Test with Claude Code:")
    print("   - Open Claude Code in your project")
    print("   - Say: 'Read README and initialize'")
    print("   - Ask: 'What are the project constraints?'")
    print("   - Agent should cite CORE_PRINCIPLES.md")
    print()
    print("4. Read documentation:")
    print("   - INSTALLATION_GUIDE.md - Complete guide")
    print("   - SYSTEM_BLUEPRINT.md - Architecture details")
    print("   - CUSTOMIZATION_GUIDE.md - How to adapt")
    print()
    print("🎉 System is ready! Happy coding!")
    print()


def main():
    """Main installer function"""
    print_header()

    if len(sys.argv) < 2:
        print("Usage: python install_memory_system.py /path/to/your/project")
        print("       python install_memory_system.py /path/to/your/project --project-type software")
        sys.exit(1)

    target_dir = sys.argv[1]
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Verify target directory
    if not os.path.exists(target_dir):
        print(f"❌ Error: Directory not found: {target_dir}")
        sys.exit(1)

    print(f"🎯 Target directory: {target_dir}")
    print()

    # Check if already installed
    if os.path.exists(os.path.join(target_dir, '_System')):
        response = input("⚠️  System already installed. Overwrite? (y/N): ").strip().lower()
        if response != 'y':
            print("Installation cancelled.")
            sys.exit(0)
        print()

    # Get project information
    project_info = get_project_info()

    # Install system
    create_folder_structure(target_dir)
    copy_system_files(target_dir, script_dir)
    create_core_files(target_dir, project_info)
    create_templates(target_dir)

    # Done
    print_next_steps()


if __name__ == '__main__':
    main()
