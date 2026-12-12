# Connect-family lexical coverage, POS, and immediate-base audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Eleven named expected forms; exact Boku coverage/POS reconciliation; borrowing history, immediate bases, and alternative derivational direction.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## 1. Exact Boku coverage

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| connect | verb | yes | yes |
| connection | noun | yes | yes |
| connective | adjective, noun | yes | yes |
| connectivity | noun | yes | yes |
| connector | — | no | no |
| disconnect | — | no | no |
| disconnection | — | no | no |
| reconnect | — | no | no |
| reconnection | — | no | no |
| connectable | — | no | no |
| unconnected | — | no | no |

**Coverage: 4/11 active, 7/11 missing.** All expected forms remain pending in the coverage snapshot. Missing words are not imported or approved here.

## 2. Historical bases: connect and connection

**Connect** is a verb borrowed from Latin *conectere* (“to bind/tie together”), entering English in the late Middle English period. It is a lexical borrowing with Latin history, not a native English root-plus-suffix construction.

**Connection** is a noun that entered through Old French from Latin *connexio*. Its spelling and history should not be flattened into a simple modern English **connect + -ion** operation. In modern usage, it has several senses: a link/relationship, the act or state of being connected, and a transport/communication link. Preserve sense distinctions.

## 3. Derivational branches

### connective and connectivity

**Connective** is an adjective and noun. Etymonline identifies the adjective as **connect + -ive**. Its noun use (a connective word or element) is lexicalized and should retain its own POS/sense record.

**Connectivity** is a noun based on **connective + -ity**, not directly connect + -ity. This layered path matters for the directed family graph.

### connector

**Connector** is a noun for a thing that joins or links other things. Oxford confirms noun POS. Its immediate-base candidate is **connect#verb + -or** as an agent/instrument noun. Do not merge it with connective: the POS and suffix branch differ.

### connectable

**Connectable** is an adjective, explicitly analyzed by Wiktionary as **connect + -able**. Keep it separate from **connected**, the past participle/adjective. The absence of connectable from active Boku is a coverage gap only, not import authorization.

## 4. Prefixal and noun-based branches

### disconnect and disconnection

**Disconnect** is a verb; Oxford confirms the verb POS and inflectional paradigm. The formal analysis **dis- + connect** is plausible, but the evidence ledger preserves the possibility that the verb was back-formed from **disconnection**. Do not settle direction without stronger historical evidence.

**Disconnection** is a noun, confirmed by Oxford. It means the act of ending a connection or a state/condition in which expected links are absent. Preserve the noun as its own lexical node. Its relationship to disconnect is historically and semantically clear, but the exact derivational direction remains unresolved.

Oxford also records **disconnect** as a noun meaning a gap/lack of connection. This POS is not included in the current named expected list, so it is a candidate for future POS review, not an approved new vocabulary item.

### reconnect and reconnection

**Reconnect** is a verb formed with **re- + connect** (“connect again”). Oxford confirms the verb POS and its inflectional forms.

**Reconnection** is a noun. Wiktionary explicitly analyzes it as **re- + connection**, with **connection** as the immediate base. This is not the same as assuming a simple **reconnect + -ion** chain. Preserve the noun-based branch.

### unconnected

**Unconnected** is an adjective formed as **un- + connected**, where connected is the past participle/adjective of connect. The base is not simply the bare verb connect. Preserve the participial/adjectival layer. Oxford confirms the adjective use of connected/disconnected; the Longman word-family listing includes unconnected as a negative adjective in the connect family.

## 5. Candidate relation map (not approved)

| Target | POS | Immediate base / relation | Review treatment |
|---|---|---|---|
| connection | noun | Old French / Latin borrowing | Historical relation; not automatically English connect + -ion |
| connective | adjective, noun | connect#verb + -ive (adjective) | POS-specific lexical senses |
| connectivity | noun | connective#adjective + -ity | Layered derivation |
| connector | noun | connect#verb + -or | Agent/instrument noun |
| connectable | adjective | connect#verb + -able | Transparent suffixal formation |
| disconnect | verb, noun | dis- + connect (verb) OR possible back-formation from disconnection | Preserve directional uncertainty and POS senses |
| disconnection | noun | relation to disconnect; exact direction unresolved | Separate noun node |
| reconnect | verb | re- + connect | Prefixal verb |
| reconnection | noun | re- + connection#noun | Noun-based prefixal branch |
| unconnected | adjective | un- + connected#participle/adjective | Layered prefixal/participial formation |

## 6. Evidence additions

The external evidence ledger now includes Oxford POS/definition records for connector, disconnect (verb), disconnection, reconnect, and connection, plus a Longman word-family listing that distinguishes noun, verb, adjective, and negative adjective forms. These sources corroborate lexical POS and family placement; they do not independently decide every immediate-base direction.

## 7. Sources

- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/connector
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/disconnect_1
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/disconnection
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/reconnect
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/connection
- Longman Dictionary of Contemporary English, connect entry (reproduced): https://education320.com/files/wdpdf/2021.connect.pdf#page=3
- Etymonline: https://www.etymonline.com/word/connect
- Etymonline: https://www.etymonline.com/word/connection
- Etymonline: https://www.etymonline.com/word/connective
- Etymonline: https://www.etymonline.com/word/connectivity
- Etymonline: https://www.etymonline.com/word/disconnect
- Etymonline: https://www.etymonline.com/word/unconnected
- Wiktionary: https://en.wiktionary.org/wiki/reconnection
- Wiktionary: https://en.wiktionary.org/wiki/connectable
- Wiktionary: https://en.wiktionary.org/wiki/unconnected

## Review boundary

This is a coverage/evidence audit only. Do not import the seven absent words automatically. Do not infer **disconnect → disconnection** or the reverse as a confirmed directed edge. Preserve **reconnection = re- + connection**, **connectivity = connective + -ity**, and **unconnected = un- + connected** as distinct layered paths. All human decisions remain pending.
