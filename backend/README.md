# ARORA / OMEGA — Phase 200+ Governed AI Runtime

## Structure

```
arora_omega/
├── app.py                  ← Main server (run this)
├── requirements.txt
├── math/                   ← Canonical equations (canon-verified)
│   ├── canonical_panel.py  C, E, Q_h, BH
│   ├── k_column.py         K-spine, temporal stack, drift
│   ├── oculuv.py           Visibility V, interference I
│   ├── oriculov.py         Aim field resolution
│   ├── oriculuv.py         Fold lattice (DERIVED)
│   ├── laser.py            Phase-lock sampler + gate
│   └── halt_gates.py       Halt check, spinal reflex
├── core/                   ← Authority, execution, receipts
│   ├── mirror.py           Mirror authority mutex
│   ├── mirror_handoff.py   Deterministic authority transfer
│   ├── action_card.py      ActionCard pipeline
│   ├── receipt_chain.py    Hash-chained tamper-evident ledger
│   ├── halt_matrix.py      Partial halt matrix + receipts
│   ├── proof_bundle.py     Proof-carrying Action Cards
│   ├── dry_run_export.py   Pre-approval simulation export
│   ├── self_check.py       Chain integrity + drift alarm
│   └── avatar_node.py      Operator interface node
├── holodeck/               ← Simulation kernel (phases 9-12)
│   └── holodeck_kernel.py  TimeSlice, CausalGraph, NPC, Governor
├── federation/             ← Multi-party (phases 13, 24, 25)
│   ├── federation.py       Unanimity commits, conflict resolution
│   └── partition_guard.py  Conservative partition detection
├── reasoning/              ← Cognitive layer (phases 27-33)
│   ├── world_packets.py    Typed world state + grounding contract
│   ├── deduce_engine.py    Deterministic deduction + proof trace
│   ├── abduce_engine.py    Hypothesis generation + quarantine
│   ├── critic_split.py     Truth/Realism/Cost/Canon critics
│   ├── reconcile_engine.py Concept packets + contradictions
│   └── animal_bus.py       Advisory evaluator outputs
├── memory/                 ← Memory lifecycle (phases 4, 32)
│   └── memory_system.py    SEED→SPROUT→PLANT→TREE + tickets
├── embodiment/             ← Physical presence (phases 37-46)
│   └── embodiment_kernel.py  Joints, sensors, spine, boot manifest
├── runtime/                ← Scheduler + health (phases 145-200)
│   ├── scheduler.py        Task queue, pause/resume, stop conditions
│   └── health.py           Full runtime health panel
└── ui/
    └── dashboard_v2.py     Operator snapshot endpoint
```

## Quick Start

```bash
pip install flask
python app.py
# Server runs on http://localhost:5050
```

## Key Endpoints

| Endpoint | Description |
|---|---|
| GET  /status | Full system state |
| GET  /health | Runtime health panel |
| GET  /api/canonical | Core equations (C, E, Q_h) |
| GET  /api/halt | Halt gate diagnostic |
| GET  /api/laser | Laser phase-lock check |
| POST /mirror/claim | Claim mirror authority |
| POST /execute | Submit ActionCard for execution |
| POST /holodeck/step | Advance holodeck tick |
| GET  /receipts/export | Export tamper-evident chain |
| POST /receipts/verify | Verify chain integrity |
| GET  /memory | Memory index + query |
| GET  /embodiment/shell_status | Shell status (authority=0 default) |
| GET  /spine/demo | Spinal metrics + reflex check |
| POST /federation/commit | Unanimity-gated shared commit |
| POST /scheduler/pause | Pause scheduler without teardown |
| GET  /self_check | Chain integrity + drift alarm |

## Core Invariants (never violated)

1. Mirror holder is the sole authority gate
2. No execution without simulation
3. Every boundary writes a receipt
4. Sensors default to OFF
5. Dream→Reality crossing requires STRUCTURE_SUMMARY only
6. Embodiment boots with authority=0
7. Halt is always available; Command Center always visible
8. Omega is the lens, not the light source


## Embodied Omega Layer
- Time Crystal center
- Light brain and spine
- 3D fractal core
- Soft transistor field binding
- 3 stable hypercubes under L7
