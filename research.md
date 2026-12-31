# GymCare – R.A. FITNESS

## Problem Statement

R.A. FITNESS currently maintains membership payment records in a physical notebook.
Monthly membership payments are recorded using member names, fees and payment dates.
The next renewal date is one calendar month after the payment date.
Equipment faults are communicated verbally to the trainer rather than through a structured maintenance log.
A lightweight digital tool could simplify membership renewal tracking and equipment complaint management.

## Target Beneficiary

- Name: Farhan Khan
- Role: Gym Trainer
- Organisation: R.A. FITNESS

## Current Workflow

- Monthly membership fee: INR 1500
- Payment records: Physical notebook
- Renewal cycle: One calendar month from the payment date
- Total equipment count: 18
- Reported faulty equipment: 2
- Maintenance complaints: Verbal communication

## Existing Solution 1: Gymdesk

Gymdesk provides membership management, recurring billing, payment reminders and attendance management.

### Suitability for R.A. FITNESS

- Its subscription-based pricing introduces a recurring software expense.
- Its broader functionality may be unnecessary for the current notebook-based workflow.
- The proposed GymCare prototype focuses on simple local payment tracking and equipment fault records.

## Existing Solution 2: GymMaintain

GymMaintain provides equipment registration, QR-based fault reporting, work orders and maintenance history.

### Suitability for R.A. FITNESS

- It offers a free plan for a single location.
- It focuses on equipment maintenance rather than membership fee management.
- A separate membership management system would still be required.

## Research Sources

### Source 1: Gymdesk Billing Software

URL: https://gymdesk.com/features/billing

- The platform supports recurring membership payments.
- Payment reminders can reduce manual billing follow-ups.
- GymCare can adopt renewal tracking without implementing online payment processing.

### Source 2: GymMaintain

URL: https://gymmaintain.com/

- Equipment faults can be recorded against individual machines.
- Repair history helps identify recurring equipment problems.
- GymCare can adopt a simplified fault register without implementing QR reporting or supplier management.

## Proposed Solution

GymCare is a lightweight, CSV-based gym management prototype.

### Primary Module: Membership Fee Tracking

- Calculate membership renewal dates.
- Identify active, due and overdue memberships.
- Display expected renewal amounts.
- Validate payment records.

### Secondary Module: Equipment Maintenance

- Record equipment faults.
- Display reported faulty machines.
- Track repair status.

## Design Decisions

- Use Python for business logic.
- Use CSV files for initial data storage.
- Avoid external payment gateways and unnecessary integrations.
- Anonymize membership records before publishing the repository.
- Keep the initial implementation small enough for local use.

## Research Limitations

The comparison is based on publicly available product documentation rather than hands-on product testing.
The trainer's software budget and preferences regarding these specific commercial products have not been confirmed.
The proposed tool is a prototype, not a replacement for professional equipment safety inspections.
