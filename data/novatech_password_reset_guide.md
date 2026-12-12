document_id: IT-SRC-004
version: 1.0
title: NovaTech Corporate Password Reset & Policy Guide
department: Identity & Access Management (IAM)
system: NovaID Single Sign-On (SSO) & Active Directory
last_updated: 2026-12-08
ai_context_tags: [password-reset, IAM, SSO, NovaID, IT-SRC-004, account-lockout]

# NovaTech Solutions: Password Reset & Complexity Policy (`IT-SRC-004`)

## Overview
This document outlines the official self-service password reset (SSPR) procedure, enterprise password requirements, and escalation protocols for **NovaTech Solutions** employees. AI IT Assistants should guide users through self-service recovery first before escalating locked or compromised accounts to the IT Service Desk.

---

## Enterprise Password Requirements
All new passwords created for **NovaID SSO** and corporate Active Directory accounts must adhere to the following security standards:

* **Minimum Length:** At least **14 characters** (16+ characters recommended using passphrases).
* **Character Complexity:** Must contain at least **three (3)** of the following four character categories:
  * Uppercase letters (`A–Z`)
  * Lowercase letters (`a–z`)
  * Numbers (`0–9`)
  * Special characters (`! @ # $ % ^ & * ( ) _ + - =`)
* **Password History:** Cannot reuse any of your **last 12 passwords**.
* **Prohibited Patterns:**
  * Cannot contain your first name, last name, or NovaTech username.
  * Cannot contain common company terms (e.g., `NovaTech`, `Nova`, `Password`, `Welcome`, `Admin`) or sequential strings (`12345`, `qwerty`).
* **Expiration & Lockout Thresholds:**
  * Standard employee passwords expire every **180 days** (privileged/admin accounts expire every **90 days**).
  * Accounts automatically lock for **30 minutes** after **5 consecutive failed login attempts**.

---

## Self-Service Password Reset (SSPR) Procedure

### Scenario A: Forgotten Password (Web Portal)
If you have forgotten your password and cannot log into your workstation or NovaID applications:

1. **Navigate to the Recovery Portal:**
   * From any web browser (desktop or mobile), go to `https://id.novatech.internal/reset`.
2. **Verify Identity:**
   * Enter your corporate email address (`username@novatech.com`) and complete the CAPTCHA challenge.
   * Select an authentication method: **NovaShield Authenticator App (Push/TOTP)** or **Registered Secondary Email**.
3. **Create New Password:**
   * Once MFA verification succeeds, enter and confirm your new password following the **Enterprise Password Requirements** above.
4. **Sync Workstation Credentials:**
   * Wait **2 minutes** for Active Directory replication.
   * If working remotely, connect to **NovaTech Connect VPN** using your new credentials, then lock (`Win + L` or `Cmd + Ctrl + Q`) and unlock your laptop to cache the new password locally.

### Scenario B: Known Password Change (Expired or Routine Update)
If you know your current password and want to update it proactively:

1. Log into the **NovaID Dashboard** (`https://portal.novatech.internal`).
2. Click your **Profile Avatar** in the top-right corner and select **Security Settings > Change Password**.
3. Enter your **Current Password**, followed by your **New Password** twice, and click **Update Credentials**.

---

## Troubleshooting Common Reset Issues

* **Not Receiving MFA Prompt:** Ensure your mobile device has an active internet connection and open the **NovaShield Authenticator** app manually to refresh pending notifications.
* **Account Locked Out (`Error: IAM-403`):** If you triggered the 5-attempt lockout threshold, wait **30 minutes** for the automatic unlock timer before attempting an SSPR reset, or follow the escalation path below for an immediate administrative unlock.
* **Mac FileVault Out of Sync:** On macOS devices, if your login screen still expects your old password after a web reset, log in with the **old password** while connected to the corporate network or VPN—macOS will automatically prompt you to sync your local keychain password.

---

## Escalation Matrix (For AI Assistant Use)

Escalate to Tier 1/Tier 2 Identity Support if the user encounters any of the following conditions:
1. User has lost access to all enrolled **NovaShield MFA** devices (new phone, lost device).
2. User is a new hire who has not yet completed initial MFA enrollment.
3. Account remains locked after completing SSPR (potential brute-force/compromise alert).

### Ticket Creation Parameters:
* **Assignment Group:** `IAM-ServiceDesk`
* **Verification Requirement (CRITICAL):** Do **NOT** reset or disclose credentials in chat. Instruct the user to call the **IT Verification Hotline (`ext. 4400` or `+1-800-555-0199`)** or join a live video verification session with their manager/government ID.
* **SLA Priority:**
  * Standard forgotten password / locked account (single user): **P3 - Medium** (Target resolution: 2 hours)
  * Executive / On-call engineer locked out during active incident: **P2 - High** (Target resolution: 30 minutes)
  * Suspected account compromise or unauthorized reset alert: **P1 - Critical** (Immediate escalation to `SecOps-SOC`)