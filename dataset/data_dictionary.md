# Data Dictionary — Active Directory Attack Path Analyzer

Synthetic dataset, Square 1-owned, free for learners.

## ad_objects.csv (~2 000 rows)

| Column             | Type   | Description                                                        |
|--------------------|--------|--------------------------------------------------------------------|
| object_id          | string | Unique identifier for the AD object (e.g. `OBJ-00001`)            |
| object_type        | string | One of `user`, `group`, `computer`, `ou`, `gpo`                   |
| name               | string | sAMAccountName / display name of the object                       |
| distinguished_name | string | Full LDAP distinguished name                                      |
| enabled            | bool   | Whether the object is enabled (`true` / `false`)                  |
| is_admin           | bool   | Whether the object has domain-admin-level privileges               |
| last_logon         | date   | ISO-8601 date of last interactive logon (users & computers only)   |
| os_version         | string | Operating system version (computers only; blank otherwise)         |

## group_memberships.csv (~5 000 rows)

| Column          | Type   | Description                                                   |
|-----------------|--------|---------------------------------------------------------------|
| member_id       | string | `object_id` of the member (user, group, or computer)          |
| group_id        | string | `object_id` of the group the member belongs to                |
| membership_type | string | `direct` (explicit member) or `nested` (via group nesting)    |

## permissions.csv (~3 000 rows)

| Column          | Type   | Description                                                         |
|-----------------|--------|---------------------------------------------------------------------|
| source_id       | string | `object_id` of the principal that holds the permission              |
| target_id       | string | `object_id` of the object the permission applies to                 |
| permission_type | string | AD permission — see list below                                      |
| is_inherited    | bool   | `true` if the ACE is inherited from a parent container              |

### Permission types

| Permission           | Risk implication                                              |
|----------------------|---------------------------------------------------------------|
| GenericAll           | Full control over the target object                           |
| GenericWrite         | Write most attributes on the target                           |
| WriteDACL            | Modify the target's access control list                       |
| WriteOwner           | Change the target's owner (then grant yourself full control)  |
| ForceChangePassword  | Reset the target user's password without knowing the current  |
| AddMember            | Add any principal to the target group                         |
| ReadLAPSPassword     | Read the local administrator password on the target computer  |
| ReadGMSAPassword     | Read the managed service account password                     |
| DCSync               | Replicate directory data (extract all password hashes)        |
| GPOWrite             | Modify a Group Policy Object (potential code execution)       |
| AllExtendedRights    | All extended rights on the target                             |
| Owns                 | Object ownership (can grant WriteDACL to self)                |
| CanRDP               | Remote Desktop access to the target computer                  |
| CanPSRemote          | PowerShell Remoting access to the target computer             |
| SQLAdmin             | SQL Server sysadmin on the target                             |

## Usage hint

Build a **directed graph** where each permission row becomes an edge from `source_id` to `target_id`, labelled with `permission_type`. Then use graph-traversal algorithms to discover multi-hop paths from low-privilege users to objects marked `is_admin = true`. Group memberships add additional edges (member → group).
