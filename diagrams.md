---
title: Diagrams and data structures
status: active
version: "1.0"
owner: atlas.arch
updated: 2026-12-09
about: how a vault draws a process and how it documents the data a component keeps
---

# Diagrams and data structures

**TL;DR:** a process is drawn in Mermaid, inside the document, with a caption that says
the same in words. The data a component keeps is documented as tables, in the form
ArcPlatform's process component uses. Nothing checks these; they are how documents in
a vault are written so that every one reads the same way (operator, 2026-12-09).

## 1. A process is drawn in Mermaid

1. Put the diagram in the document it explains, as a `mermaid` code block. GitHub and
   Obsidian draw it. No image file, no drawing tool.
2. Write a caption straight under it that says the same thing in words. A reader whose
   viewer does not draw Mermaid, and an agent, must lose nothing.
3. Pick the kind by what is shown:

   | To show | Use |
   |---|---|
   | Steps, decisions, who passes what to whom | `flowchart` |
   | Calls between components, in time order | `sequenceDiagram` |
   | The states one record moves through | `stateDiagram-v2` |

4. Show who is responsible for what, and what information passes. Hosts, containers
   and ports are a different picture: draw them only in a document about deployment,
   and say so in its caption.
5. A box carries the name the text uses. A component is named by its slug in
   `registry/io-graph.yml`.
6. Label every arrow with what passes along it.
7. Keep it to one screen. Past about fifteen boxes, split it into two diagrams.
8. Do not let colour alone carry meaning.

Example:

````markdown
```mermaid
flowchart LR
    register[process register] -->|project code| engine[process engine]
    engine -->|stage and gate state| dashboard
    engine -->|task to create| tasks[task tool link]
```

*The process register passes each project code to the process engine. The engine passes
stage and gate state to the dashboard, and each task to create to the task tool link.*
````

A drawing of the whole vault is not written by hand: `registry/graph.md` is generated
from the io-graph by the validator.

## 2. Data is documented as tables

The model is `components/process/docs/process-data-structures.md` in Atlas-ArcPlatform.
One document per component that keeps data, named `<component>-data-structures.md`, in
`components/<slug>/docs/`. It records what is built. The component's contracts stay
the authority on what another component may rely on, so nobody pins this document.

It has these parts, in this order:

1. **Head.** What the document covers, the code version it was read from as tag and
   commit, and how to regenerate it. Then the key to the tables below it.
2. **The tables.** One row per table, grouped by area:

   | Area | Table | One row is |
   |---|---|---|
   | Project register | `process_project` | One project code from the register. |

3. **Relationships.** One row per foreign key:

   | Child table | Column | Parent table | Parent rows per child | Child rows per parent | On delete |
   |---|---|---|---|---|---|
   | `process_projectstage` | `project_id` | `process_project`.`id` | exactly one | none, one or many | PROTECT |

   A reference the database does not enforce is listed under its own heading.
4. **Uniqueness rules and indexes.** Table, rule, columns, and when it applies.
5. **Table definitions.** One section per table: a sentence that says what one row is,
   then every column:

   | Column | Type | Empty? | Key | Notes |
   |---|---|---|---|---|
   | `id` | bigint | no | PK | Generated row number. |

   Key is PK, FK with its target, or U for unique. "Empty?" says whether the column
   may hold no value.
6. **How the data is handled.** The rules in plain sentences: what is never deleted,
   what is edited in place, what follows what.

Rules for the document:

- **Generate it from the code** once the code exists, and say so at the top:
  "regenerate, do not edit by hand". ArcPlatform's generator is
  `meta/process_data_structures.py` in its vault; it reads a Django model file. The
  method ships no generator.
- **Before the code exists**, write the same parts by hand and say at the top that the
  structure is proposed and who agreed it.
- **The picture of the tables comes from the same source as the tables.** ArcPlatform
  draws it with Graphviz and commits the `.dot` source with the `.svg` and `.pdf` beside
  the document. A structure of a few tables may use a Mermaid `erDiagram` in the
  document. Either way the tables are the record and the picture is a view of them.
- **Say "table", "column", "row" and "key".** Give each table one sentence a person who
  does not know the code can read.

## 3. What this replaces

Nothing in a vault has to be redrawn. A document takes this form when it is next
written or regenerated.
