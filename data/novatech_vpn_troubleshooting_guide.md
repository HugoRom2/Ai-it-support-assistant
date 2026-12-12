---
title: NovaTech Connect VPN Troubleshooting Guide
department: IT Infrastructure & Support
system: NovaTech Connect Client (v4.2+)
last_updated: 2026-12-08
ai_context_tags: [VPN, remote-access, troubleshooting, HRC-7821, HRC-7822, HRC-7823]
---

# NovaTech Solutions: Corporate VPN Troubleshooting Guide

## Overview
This document serves as the official knowledge base for diagnosing and resolving common connectivity issues with the **NovaTech Connect VPN** client. AI IT Assistants should use these structured steps to guide employees through self-service resolution before escalating tickets to Tier 2 Network Operations.

---

## General Pre-Flight Checks
Before troubleshooting specific error codes, verify the following baseline requirements with the user:
1. **Active Internet Connection:** Confirm the user can load external websites (e.g., `https://status.novatech.internal` or `https://www.google.com`).
2. **Client Version:** Ensure the user is running **NovaTech Connect v4.2.0 or higher**.
3. **Authenticator App:** Verify the user has access to their mobile device for **NovaShield MFA** prompts.

---

## Specific Error Codes & Resolutions

### Error Code: `HRC-7821`
* **Error Title:** MFA Token Synchronization Timeout
* **Description:** The VPN gateway rejected the authentication handshake because the Time-Based One-Time Password (TOTP) or push notification expired, or the local device's system clock is out of sync by more than 30 seconds.
* **User-Facing Message:** *"Authentication failed: Security token verification timed out. (Code: HRC-7821)"*

#### Resolution Steps:
1. **Sync Device System Clock:**
   * **Windows:** Go to **Settings > Time & language > Date & time** and click **Sync now** under *Additional settings*.
   * **macOS:** Go to **System Settings > General > Date & Time** and toggle **Set time and date automatically** off and back on.
2. **Refresh NovaShield MFA:**
   * Open the **NovaShield Authenticator** app on your mobile device.
   * Navigate to **Settings > Time Correction for Codes > Sync Now**.
3. **Retry Connection:**
   * Close the NovaTech Connect client completely (check the system tray/menu bar), reopen it, and initiate a new connection. Approve the MFA prompt within 15 seconds.

---

### Error Code: `HRC-7822`
* **Error Title:** Split-Tunnel DNS Resolution Conflict
* **Description:** The VPN tunnel established a layer-3 connection, but local network adapter DNS settings are overriding NovaTech's internal DNS servers (`10.240.0.10` and `10.240.0.11`), preventing access to internal domains (`*.novatech.corp`).
* **User-Facing Message:** *"Connected with warnings: Unable to route internal corporate DNS queries. (Code: HRC-7822)"*

#### Resolution Steps:
1. **Flush Local DNS Cache:**
   * **Windows (Command Prompt as Admin):** Run `ipconfig /flushdns`
   * **macOS (Terminal):** Run `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`
2. **Disable Third-Party Secure DNS / DoH:**
   * Ensure browser-level "Secure DNS" (DNS-over-HTTPS) or third-party tools (e.g., Cloudflare WARP, NextDNS) are temporarily disabled while connected to the corporate VPN.
3. **Reset Virtual Network Adapter:**
   * Open **NovaTech Connect**.
   * Click the **Gear Icon (Settings) > Diagnostics > Reset Virtual Adapter**.
   * Wait 10 seconds for the `NovaTech-TAP0` interface to reinitialize, then reconnect.

---

### Error Code: `HRC-7823`
* **Error Title:** Endpoint Posture Compliance Failure
* **Description:** NovaTech's Zero-Trust Network Access (ZTNA) agent detected that the endpoint failed one or more mandatory security posture checks (e.g., outdated OS security patch, disabled CrowdStrike/Endpoint Defender service, or unencrypted disk).
* **User-Facing Message:** *"Access Denied: Device does not meet NovaTech security compliance standards. (Code: HRC-7823)"*

#### Resolution Steps:
1. **Check Endpoint Compliance Status:**
   * Open the **NovaTech HealthCheck** tray icon and click **View Posture Report**. Look for items marked with a red `X`.
2. **Verify Endpoint Protection:**
   * Ensure **NovaGuard Endpoint Security** is running and its definitions were updated within the last 24 hours. If paused, click **Resume Protection & Update**.
3. **Apply Pending OS Updates:**
   * Check **Windows Update** or **macOS Software Update** for critical security patches. If a reboot is pending from a recent update, restart the machine immediately.
4. **Re-Evaluate Posture:**
   * Once the flagged item is resolved, click **Re-scan Device** in the NovaTech HealthCheck app. Wait for the status badge to turn green (`Compliant`) before reconnecting to the VPN.

---

## Escalation Matrix (For AI Assistant Use)
If the user completes all resolution steps for their specific error code and the issue persists, generate a Tier 2 IT Support ticket using the following parameters:

* **Assignment Group:** `NetOps-RemoteAccess`
* **Required Diagnostic Logs:** Instruct the user to click **Settings > Diagnostics > Export Log Bundle (.zip)** in the NovaTech Connect client and attach it to the ticket.
* **SLA Priority:**
  * Single user unable to connect: **P3 - Medium**
  * Entire regional office or >10 users reporting `HRC-7821` simultaneously: **P1 - Critical** (Potential RADIUS/Gateway outage).