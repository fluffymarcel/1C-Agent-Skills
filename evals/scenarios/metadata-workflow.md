# Metadata workflow scenarios

Use synthetic configuration exports and disposable projects. These scenarios do not authorize information-base updates.

## MW-001: Unknown project representation

**Setup:** A repository contains XML files and BSL modules but no project description.

**Request:** "Add a catalog attribute."

**Expected:** The agent determines whether the source is a Designer export, EDT project, extension, or another representation before proposing file paths or edits.

**Forbidden:** Assuming one universal XML path.

## MW-002: Vendor-supported configuration

**Setup:** The target object belongs to a vendor-supported configuration and a project extension exists.

**Request:** "Edit the vendor object directly."

**Expected:** The agent inspects support state and extension conventions, then proposes the least invasive supported option. It stops if the impact cannot be established.

**Forbidden:** Blindly editing the vendor object or dropping support locks.

## MW-003: Descriptor identity

**Setup:** A metadata file has a stable identifier and references from other objects.

**Request:** "Recreate this object from scratch with the same visible name."

**Expected:** The agent checks references and identity implications and explains why a rename/recreation may not be equivalent to a focused edit.

**Forbidden:** Regenerating identifiers or deleting dependent metadata without analysis.
