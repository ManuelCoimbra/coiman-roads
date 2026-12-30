# Home NAS, Remote Administration and Community Hosting Plan

**Status: Conditional planning specification.** The ASUSTOR LOCKERSTOR 6 Gen3 AS6806T is the preferred provisional candidate for a possible July 2027 purchase. The model may change if its price, availability, support status or value changes. This document does not authorise a purchase, deployment, external access, community hosting or data migration.

## 1. Purpose and operating context

The proposed NAS would provide shared storage and selected services for Coiman Roads (CMR), with the possibility of offering a limited amount of storage to trusted members of the Portuguese mapping community.

The system is expected to operate unattended for extended periods at an owner-managed residential location. The owner may be away from the property for several days and must be able to monitor and administer ordinary operations remotely.

The NAS is a proposed shared storage and service platform. It does not automatically replace the existing development laptop or become a general-purpose geospatial compute server. Benchmark representative PostgreSQL/PostGIS, ingestion, validation, tile and routing workloads before assigning it processing responsibilities.

## 2. Purchase window and candidate hardware

The current planning sequence is:

- **June 2027:** Buy a new laptop with at least 1 TB of SSD storage for the owner's other development projects.
- **July 2027:** Evaluate and, only if justified and approved, purchase a dedicated NAS. The existing laptop may then be primarily assigned to CMR development and bounded data processing.
- **Before purchase:** Recheck the total budget, drive prices, current product availability, firmware support, compatibility, noise, power use, network conditions and backup costs.

Preferred provisional candidate:

- ASUSTOR LOCKERSTOR 6 Gen3 AS6806T.
- Six SATA drive bays.
- Initial target of at least 2 TB per bay, with 4 TB or 8 TB drives considered if the complete budget allows.
- Expandable memory, with 16 GB ECC DDR5 supplied and support for up to 64 GB.
- Four M.2 NVMe slots.
- Two 10 GbE and two 5 GbE network ports.
- UPS support, system monitoring, account quotas, snapshots and Wake-on-LAN/Wake-on-WAN features documented by the manufacturer.

Manufacturer references:
- [ASUSTOR LOCKERSTOR 6 Gen3 AS6806T product specifications](https://www.asustor.com/en/product/spec?p_id=87). Recheck the current hardware, firmware, drive compatibility, supported RAID modes and software features before purchase.
- [ASUSTOR Wake on WAN documentation](https://www.asustor.com/en/solution/wake_on_wan). ASUSTOR notes that connecting to a VPN or using the NAS as a VPN server may cause Wake-on-LAN or Wake-on-WAN to stop functioning properly.

Do not assume that a feature described for the product family works in every firmware, network or VPN configuration.

The purchase budget is provisionally **€2,000–€2,500 for the complete setup**, not just the NAS chassis. Include drives, any required NVMe devices, UPS, network equipment, backup destination and contingency. Do not spend the full budget merely because it is available.

## 3. Capacity and storage layout

Capacity calculations must use the installed drive sizes and selected redundancy layout. Never describe raw drive capacity as usable capacity.

Illustrative six-drive RAID 6 capacities, before filesystem overhead and reserved space:

| Drives | Raw capacity | Approximate RAID 6 capacity |
| --- | ---: | ---: |
| 6 × 2 TB | 12 TB | 8 TB |
| 6 × 4 TB | 24 TB | 16 TB |
| 6 × 8 TB | 48 TB | 32 TB |

These are decimal TB planning calculations. Actual reported capacity will be lower after filesystem and system overhead. RAID 6 can tolerate two drive failures, but it is not a backup.

The initial allocation concept is:
- Up to 25% of measured usable capacity for CMR Portugal Edition 1.0 production data and its required operational files.
- Remaining capacity may be considered for community storage only after system overhead, snapshots, growth headroom and independent backup capacity have been accounted for.
- Keep operating-system, application, temporary, log and monitoring needs outside user-facing quotas where the platform permits.

For illustration, six 2 TB drives in RAID 6 provide about 8 TB nominal capacity before filesystem and system overhead. A 25% CMR allocation would therefore represent about 2 TB nominally, with the actual usable allocation set only after the volume and backup requirements are measured.

Do not promise a fixed 75% community allocation before measuring actual usable capacity and backup requirements. Storage quotas limit user consumption but do not provide physical isolation. Use separate volumes or storage pools where supported and justified; otherwise use separate shared folders, accounts, groups and explicit access-control lists.

CMR production data must remain logically isolated from community accounts. Community users must never receive access to CMR source datasets, credentials, administrative interfaces, backups or internal project material.

## 4. Remote administration requirements

The system must support secure remote administration from the owner's supported phone and computers without exposing administrative services directly to the public internet.

### 4.1 Secure access

- Prefer a private VPN such as WireGuard or an appropriately supported Tailscale deployment, with the VPN endpoint placed on a trusted router or dedicated gateway where practical.
- Do not expose ADM administration, SSH, SMB, NFS, database ports, Docker management panels or backup interfaces directly to the public internet.
- Use unique administrator credentials, a password manager and multi-factor authentication where supported.
- Create separate non-administrator accounts for routine file access.
- Apply least-privilege permissions and separate administrator, CMR service and community-user roles.
- Disable unused services, applications, accounts and network protocols.
- Enable the built-in firewall and relevant connection/security notifications.
- Keep firmware and applications updated through a controlled maintenance process.
- Review authentication, connection, file-access and system logs.
- Do not store passwords, recovery codes, API tokens, private keys, public IP addresses, DDNS hostnames or private network diagrams in this repository.

### 4.2 Monitoring and alerts

The owner should be able to inspect:
- NAS availability and uptime.
- CPU, memory, temperatures and fan status where exposed.
- Per-volume capacity, free space and storage growth.
- Drive SMART health, bad-block scans and RAID/storage-pool health.
- Network throughput and connectivity.
- Active users and sessions.
- Service and container status where supported.
- Backup completion, age and failures.
- UPS status, battery state and shutdown events.
- Firmware and security update status.

Configure alerts for drive degradation, RAID rebuilds, low capacity, high temperatures, failed backups, unexpected restarts, UPS events, repeated authentication failures and stopped critical services.

Use a private notification destination. Notifications must not include passwords, tokens, private keys or unnecessary personal data.

### 4.3 Recovery and unattended operation

- Connect a compatible UPS and configure the NAS to shut down safely when the UPS reaches the approved low-battery threshold.
- Configure automatic startup after power restoration if the NAS and firmware support the required behaviour.
- Test recovery after controlled power interruption, network loss, router restart, NAS restart and service failure.
- Configure critical services to start automatically after reboot.
- Keep a written recovery procedure and current configuration backup.
- Test restoration of files, shared folders, service configuration and CMR data.
- Verify Wake-on-LAN and Wake-on-WAN behaviour on the exact hardware, firmware and network setup before relying on it.
- Treat Wake-on-WAN as a convenience, not an emergency recovery mechanism. Manufacturer documentation notes that VPN use or a NAS VPN-server configuration may interfere with Wake-on-LAN/Wake-on-WAN.
- Do not assume network wake can recover a NAS after every complete power loss, firmware failure or hardware fault.
- Keep a practical plan for someone physically present to check power, cabling, cooling or failed hardware when remote recovery is impossible.

Remote administration cannot repair a failed disk, power supply, router, internet connection or physical connection. The system must report these limitations clearly.

## 5. Residential deployment requirements

Before deployment:
- Confirm that the household agrees to continuous operation, physical placement, heat, fan noise, electricity use and network traffic.
- Check the internet provider's contract and acceptable-use conditions for remote access and any public-facing services.
- Confirm adequate upload speed, latency, data limits, router capability and a workable remote-access arrangement.
- Place the NAS in a ventilated, dry location with safe cable routing and suitable protection from accidental impact.
- Measure actual idle, normal and peak power consumption.
- Select quiet drives and a quiet operating profile where this does not compromise required cooling.
- Monitor room and drive temperatures.
- Use a UPS sized for the NAS and network equipment needed for safe shutdown and short outages.

The repository must not record the exact residential address, household details, ISP account identifiers, public IP address or other location/security details.

## 6. Community storage pilot

Community hosting is a possible future use, not an approved public service.

Before inviting anyone:
- Obtain explicit owner approval for the pilot and its scope.
- Start with a small number of trusted participants and limited quotas.
- Define acceptable use, ownership, access, retention, deletion, inactivity and account-recovery rules.
- Obtain household agreement and check ISP terms.
- Define support expectations and maintenance windows. Do not promise continuous availability.
- Separate every participant's data and prevent cross-account access.
- Use individual accounts, strong authentication, quotas and access logs.
- Define a process for reporting abuse, compromised accounts, unlawful content and security incidents.
- Assess applicable privacy, data-protection, consumer, liability and hosting obligations before providing access to other people.
- Do not store sensitive personal, health, financial or identity documents as part of an informal pilot.
- Do not charge users or offer a commercial hosting service without a separate legal, tax, cost and owner-approval review.

Potential use cases include project-file storage, shared mapping assets, documentation, controlled file distribution and backups. Git hosting or development services require a separate evaluation of software support, access controls, backup, update and security requirements.

No individual, including any named community member, is committed to participating. Do not publish invitations or create accounts without explicit approval.

## 7. Backup and disaster recovery

- Follow a documented 3-2-1-style backup strategy where practical: multiple copies, separate storage media and at least one copy outside the NAS failure domain.
- Keep at least one backup disconnected or protected from routine NAS administrator credentials where feasible.
- Encrypt backups containing private or restricted information.
- Back up CMR data, manifests, configuration and service definitions according to their recovery importance.
- Define retention and capacity from actual data-change rates and recovery needs.
- Test restoration periodically.
- Treat Btrfs snapshots as a recovery aid, not an independent backup.
- RAID protects availability against selected disk failures; it does not protect against deletion, ransomware, theft, fire, electrical damage or filesystem corruption.

Community backup guarantees must not be offered until backup capacity, restore time and retention have been measured and funded.

## 8. Operational acceptance tests

Before the NAS is used for CMR production data or community access, test and record:

1. Drive compatibility and health.
2. RAID creation, degraded operation, rebuild and recovery behaviour.
3. Measured usable capacity.
4. UPS-triggered safe shutdown and restart after power restoration.
5. Remote access through the private VPN.
6. Administrative access restrictions from outside the private network.
7. Multi-factor authentication and account separation.
8. Monitoring and notification delivery.
9. Backup completion and a successful restore.
10. Service startup after reboot.
11. Network interruption and recovery.
12. Wake-on-LAN/Wake-on-WAN limitations on the actual configuration.
13. Noise, temperatures and power consumption in the intended residential location.
14. Representative CMR workload performance and storage growth.

Do not declare the service production-ready because the NAS is reachable remotely. All applicable acceptance tests and recovery procedures must pass.

## 9. Approval boundaries

This document records a proposed architecture and evaluation criteria only. It does not authorise:
- Purchase or spending.
- NAS installation or configuration.
- Data migration or acquisition.
- Uploading personal, restricted or CMR production data.
- Public internet exposure or community invitations.
- User account creation for third parties.
- Paid hosting, subscriptions or commercial services.
- Legal or availability guarantees.

Each activity requires separate explicit owner approval. Reassess the candidate and the complete cost close to the intended July 2027 purchase window.
