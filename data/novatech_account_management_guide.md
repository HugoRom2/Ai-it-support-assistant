document_id: KB-IAM-002
version: 1.0
title: NovaTech Account Lockout & Lifecycle Management Guide
department: Identity & Access Management (IAM)
system: NovaID SSO, Active Directory & HRIS Sync
last_updated: 2026-12-08
ai_context_tags: \[account-management, account-lockout, unlock-procedure, KB-IAM-002, IAM, NovaID\]

# NovaTech Solutions: Account Lockout & Management Guide (`KB-IAM-002`)

## Overview

This document provides standardized procedures for diagnosing, resolving, and escalating user account lockouts and access states across **NovaTech Solutions** environments (`NovaID SSO`, `Active Directory`, and `Microsoft 365`). AI IT Assistants should use this guide to identify the root cause of a lockout and direct users through the appropriate unlock workflow.

## Account Lockout Triggers & Status Codes

An employee's account may enter a locked or suspended state due to automated security controls or lifecycle events:

* **Standard Brute-Force Protection (`IAM-403`):** Triggered after **5 consecutive failed login attempts** within a 15-minute window. Automatically clears after **30 minutes**.

* **Cached Credential Loop (`IAM-405`):** Occurs when a user recently changed their password (`IT-SRC-004`), but an un-updated mobile device, background service, or mapped network drive repeatedly submits the old password.

* **Suspicious Activity / Impossible Travel (`SEC-901`):** Triggered by **NovaShield Risk Engine** when login attempts originate from unrecognized geolocations or high-risk IP addresses. Requires manual Security Operations review.

* **Administrative / HR Suspension (`IAM-409`):** Triggered when an employee goes on extended leave, misses mandatory compliance training beyond the grace period, or undergoes offboarding.

## Account Unlock Procedures

### Scenario A: Automated Self-Service Unlock (Standard Lockout `IAM-403`)

If the lockout was caused by mistyped passwords and the user still remembers their valid password:

1. **Wait for Automatic Expiration (Optional):**

   * Standard lockouts automatically reset after **30 minutes** with no administrative intervention required.

2. **Immediate Self-Service Unlock via NovaID:**

   * Open a browser on any device and navigate to `https://id.novatech.internal/unlock`.

   * Enter your corporate email (`username@novatech.com`) and complete the CAPTCHA.

   * Approve the **NovaShield MFA** push notification or enter a 6-digit TOTP code.

   * Click **Unlock Account**. Active Directory replication completes within **2 minutes**.

### Scenario B: Resolving Cached Credential Lockout Loops (`IAM-405`)

If an account repeatedly re-locks every few minutes after being unlocked:

1. **Disconnect Mobile Devices:**

   * Temporarily enable **Airplane Mode** on personal/corporate smartphones configured with corporate email (`Outlook`, `Teams`, or native mail clients).

2. **Clear Windows Credential Manager:**

   * Open **Control Panel > Credential Manager > Windows Credentials**.

   * Remove any saved entries referencing `novatech.internal`, `MicrosoftOffice16`, or `NovaTech-VPN`.

3. **Update Mobile Passwords:**

   * Re-enable network access on mobile devices, open **Outlook / Teams**, and re-authenticate with the current password before unlocking the workstation.

### Scenario C: Administrative Unlock (Tier 1 Service Desk)

If self-service unlock fails or the user lacks access to NovaShield MFA:

1. Verify the user's identity via live voice/video check using employee ID and manager confirmation.

2. In the **NovaID Admin Console**, inspect the **Audit Logs > Lockout Source** field to ensure no active malicious IP spray is occurring.

3. Select **Clear Lockout Flag** and force an incremental sync to Entra ID / Active Directory.

## Escalation Matrix (For AI Assistant Use)

AI Assistants must evaluate the lockout error code before routing tickets:

* **Do NOT attempt automated unlock** if the account displays status `SEC-901` (Security Hold) or `IAM-409` (HR/Compliance Hold).

### Ticket Creation Parameters:

* **Standard Lockout / Self-Service Failure (`IAM-403` / `IAM-405`):**

  * **Assignment Group:** `IAM-ServiceDesk`

  * **SLA Priority:** **P3 - Medium** (Target response: 1 hour)

  * **Required Info:** User email, workstation hostname, and timestamp of last failed login.

* **Security / Suspicious Activity Lockout (`SEC-901`):**

  * **Assignment Group:** `SecOps-SOC`

  * **SLA Priority:** **P1 - Critical** (Immediate routing)

  * **Required Info:** Source IP address (if visible in error details) and user's current physical travel status.

* **HR / Compliance Suspension (`IAM-409`):**

  * **Assignment Group:** `HR-PeopleOps-Tech`

  * **SLA Priority:** **P3 - Medium**

  * **Required Info:** Employee ID and manager email address for reinstatement approval.