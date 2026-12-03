## Day 13 — Linux Volume Management (LVM)

**Task**

- Understand the three LVM layers (PV -> VG -> LV) and inspect them with `lsblk`, `pvs`, `vgs`, `lvs`, `df -h`
- Create a Physical Volume, a Volume Group and a Logical Volume
- Format and mount the logical volume
- Extend a mounted volume online, and persist it across reboots with `/etc/fstab`
- Practice the operations that follow in real work: add a disk to a VG, move data off a disk, snapshot
- Know exactly which commands destroy data before running them

![WSL2 environment and the initial `lsblk -f` disk layout - ext4 on sda/sdb/sdd, swap on sdc, no LVM yet](images/01-environment-lsblk-layout.png)

*Figure 13.1 — WSL2 environment and the initial `lsblk -f` disk layout - ext4 on sda/sdb/sdd, swap on sdc, no LVM yet*

### Solution

#### Prerequisite - Become root and install the tools

**Why:** LVM metadata lives in every device's first few sectors. Only root may write there.

#### Task 1: Check Current Storage

**Why:** Never create a PV before knowing what is already on the disk. This step is what stops you from
overwriting a partition full of data.

`lsblk -f` marks LVM objects as `TYPE=lvm` and `lvm`, and shows `dm-0` style device-mapper names
(`/dev/mapper/devops-vg-app-data`) next to the friendly `/dev/devops-vg/app-data` path.

#### Task 2: Create Physical Volume

**Why:** You need unallocated block storage. Use a real spare disk if you have one, otherwise create a
loop-backed virtual disk - it behaves like a real device for every LVM operation.

Option A - a real spare disk (verify it is genuinely empty first):

![`pvs` not found, then `apt install -y lvm2` pulling in the LVM userland](images/02-install-lvm2.png)

*Figure 13.2 — `pvs` not found, then `apt install -y lvm2` pulling in the LVM userland*

In this lab `/dev/sdb` was **not** empty: `blkid` reported an `ext4` signature, so `pvcreate` refused with
`Can't open /dev/sdb exclusively` / `device has a signature`. That is the safe outcome - LVM stopping you
from clobbering data - and it is why Option B exists.

Option B - a 1 GiB loop file (no hardware needed, safe on a laptop):

Notes on this step:
- `-f` asks the kernel for a **free** loop device, `-P` asks it to scan for partitions on it.
- `/tmp` is a normal directory on Ubuntu, but on some distros it is `tmpfs` (RAM). Check with `df -h /tmp`;
if it says `tmpfs`, put the file in `~/` or `/var/tmp` instead so you do not consume 1 GiB of memory.
- To find the device later without guessing: `losetup -j /tmp/disk1.img`
- Never type `of=/dev/sdb` in that `dd` command - `of=` is the **output**, so it writes and destroys the disk.

Because `/dev/sdb` was already signed, `vgcreate` on it failed the same way and the lab switched to the loop
file: `wipefs -n /dev/sdb` (read-only inspection) confirms the signature, then `dd` creates `/root/disk1.img`
and `losetup -fP` attaches it as `/dev/loop0`.

![`pvs`, `vgs`, `lvs` empty before anything is created, with `df -h` and `df -hT` for the same disks](images/03-pvs-vgs-lvs-empty.png)

*Figure 13.3 — `pvs`, `vgs`, `lvs` empty before anything is created, with `df -h` and `df -hT` for the same disks*

For the rest of the day, set the device in one variable so you can switch between option A and B:

Optional but production-realistic: partition the disk first, and put the PV on the partition.

##### Create the Physical Volume

**Why:** `pvcreate` writes the LVM metadata (a label) into the device and marks the space as available to
LVM. This is the point of no return for data already on that device.

**DESTRUCTIVE - `pvcreate` overwrites the first few sectors and any existing filesystem signature on that
device. Never run it on a disk that has data you have not backed up or verified is empty.**

If `pvcreate` refuses because it found a signature:

Real LVM output lines to recognise:

`VG` showing `0` means the PV is not yet part of any volume group - expected at this stage.

![`findmnt` - the full mount table, one line per mount, before the new filesystem exists](images/04-findmnt-mount-table.png)

*Figure 13.4 — `findmnt` - the full mount table, one line per mount, before the new filesystem exists*

#### Task 3: Create Volume Group

**Why:** The VG pools one or more PVs into a single pool of physical extents (PEs, 4 MiB by default) that
logical volumes are carved out of.

Choosing the extent size: 4 MiB is the default and fine for a lab. For volumes in the terabytes use
`-s 8M` so the VG does not accumulate hundreds of thousands of tiny extents:

Check which PVs the VG is built from:

#### Task 4: Create Logical Volume

**Why:** An LV is the block device you actually format, mount and hand to an application.

Other allocation styles you will meet:

`lvs` attribute column, first two characters, decoded:

| Attr prefix | Meaning |
|-------------|---------|
| `-wi-ao----` | normal LV: `-w` no write, `-i` inherited, `-a` active, `-o` open |
| `swi-a-s---` | snapshot LV (`s` at position 1) |
| `o--ri-------` | origin LV (the real volume a snapshot was taken from) |

![`/dev/sdb` inspection with `lsblk`/`blkid`/`fdisk -l`, then `pvcreate` refusing because the disk already carries a signature (and `-z y` rejected on…](images/05-sdb-inspect-pvcreate-refused.png)

*Figure 13.5 — `/dev/sdb` inspection with `lsblk`/`blkid`/`fdisk -l`, then `pvcreate` refusing because the disk already carries a signature (and `-z y` rejected on…*

#### Task 5: Format and Mount

**Why:** An LV is just a block device until you put a filesystem on it. Format once, then mount.

**DESTRUCTIVE - `mkfs` erases everything on the device it is given. Never point it at a device that holds
data, and never format a physical device that has already been `pvcreate`'d.**

Expected shape of the `df` line:

Proof the filesystem is independent of the LV size - write a file:

##### Persist the mount across reboots

**Why:** A `mount` you type by hand lives in kernel memory only. `/etc/fstab` makes it survive a reboot -
and use the **UUID**, because `/dev/sdb` names can move between reboots on VMs and USB disks.

![`vgcreate` on `/dev/sdb` refused, `wipefs -n`/`blkid` confirm the signature, then `dd` builds the 1 GiB loop file `/root/disk1.img`](images/06-vgcreate-refused-loop-file-dd.png)

*Figure 13.6 — `vgcreate` on `/dev/sdb` refused, `wipefs -n`/`blkid` confirm the signature, then `dd` builds the 1 GiB loop file `/root/disk1.img`*

Field meanings for that line: `UUID=...` source, mount point, filesystem type, options, `dump` (0 for
non-root), `fsck` pass order (2 for ext2/3/4, 0 for swap/xfs-btrfs).
`nofail` prevents a missing volume from dropping the server into an emergency shell - a good habit in cloud.

#### Task 6: Extend the Volume

**Why:** Growing storage is the whole point of LVM. `lvextend` makes the block device bigger;
`resize2fs` grows the filesystem to fill it. Do both, or the filesystem still reports the old size.

The one-command form, which is what you should use in scripts because it cannot forget step two:

Consume everything left in the VG:

With an **xfs** filesystem `resize2fs` does not work - use `xfs_growfs` on the mount point instead:

![`mkfs.ext4 -L appdata` on the LVM LV, then `mount`, and `df -h`/`findmnt`/`lsblk -f`/`vgs`/`lvs` proving `/dev/mapper/devops-vg-app-data` is live at…](images/07-mkfs-mount-lvm-loop.png)

*Figure 13.7 — `mkfs.ext4 -L appdata` on the LVM LV, then `mount`, and `df -h`/`findmnt`/`lsblk -f`/`vgs`/`lvs` proving `/dev/mapper/devops-vg-app-data` is live at…*

**DESTRUCTIVE - shrinking.** There is no online way to shrink ext4 and none at all for xfs.

##### Add more space to the volume group

**Why:** The usual real-world trigger - the VG ran out of free extents and you bought/attached a new disk.

#### Bonus: Extra LVM Drills

##### Move data off a disk, then remove it

**Why:** Replacing a failing disk without downtime: `pvmove` relocates the LVs to other extents in the VG,
then you detach the old PV. A `vgextend` must have added spare space first (Step 9).

**DESTRUCTIVE-ish - `pvmove` moves live data. Do not interrupt it; an interrupted `pvmove` leaves a PV with
partial metadata and you will need `vgcfgrestore`.**

##### LVM snapshot

**Why:** A snapshot is a copy-on-write point-in-time LV. Space is only consumed when the **origin** changes,
which makes cheap pre-upgrade safety nets.

![Persisting the mount: `blkid` yields the UUID, the `UUID=...` line is appended to `/etc/fstab`, then `mount -a` + `findmnt` re-resolve…](images/09-fstab-uuid-persist-mount.png)

*Figure 13.8 — Persisting the mount: `blkid` yields the UUID, the `UUID=...` line is appended to `/etc/fstab`, then `mount -a` + `findmnt` re-resolve…*

##### Use an LV as swap

**Why:** VMs frequently need swap that can be grown later - exactly what LVM is good at.

The `2>/dev/null ||` on the `swapon` line is a typo-guard: if you typed the wrong LV path, `swapon` fails
loudly on the second attempt instead of silently enabling the wrong volume.

##### Teardown (destructive, run only when you are finished)

**Why:** Reversing the lab properly, in the only order that works: stop using, unmount, remove LVs, remove
the VG, remove the PV label, release the device. Skipping a level leaves `vgremove` complaining.

**DESTRUCTIVE - everything below deletes the volumes and every file inside them. Take a backup first if any
of it matters.**

![`vgs`/`lvs`/`df` before the grow, then `lvextend -r -L +200M` extending the LV and the filesystem online: `df` goes 452M -> 637M](images/08-lvextend-resize2fs-online.png)

*Figure 13.9 — `vgs`/`lvs`/`df` before the grow, then `lvextend -r -L +200M` extending the LV and the filesystem online: `df` goes 452M -> 637M*

#### Commands Used

### Verification

- `pvs` lists one PV with `VG` = `0` before `vgcreate`, then with `VG` = `devops-vg` after
- `vgs` shows `devops-vg` with `LVs` = 1 and `VFree` lower than `VGSize` after `lvcreate`
- `lvs` shows `app-data` at `500.00m`
- `df -h /mnt/app-data` shows ~484M used 1% on `/dev/mapper/devops-vg-app-data` (ext4 metadata is
reserved, which is why 500M reads as 484M)
- After `lvextend -L +200M` **without** `resize2fs`, `df` still showed the old size - the proof that
the LV and the filesystem are two separate layers
- After `resize2fs`, `df` showed the larger size
- `mount -a` succeeded and `findmnt /mnt/app-data` resolved the UUID from `/etc/fstab`
- `vgextend` + `lvextend -r -l +100%FREE` grew the volume in place
- `lvs -a -o lv_name,lv_size,lv_attr,origin` showed the snapshot and marked the origin as `o--ri-`
- Teardown left `lvs`, `vgs`, `pvs` empty and `grep -n devops-vg /etc/fstab` returned nothing

### Key Learnings

- LVM is three layers: **PV** (a block device labelled for LVM), **VG** (a pool of 4 MiB physical extents), **LV** (a device carved out of that pool). `pvs`/`vgs`/`lvs` map 1:1 to the three layers.
- Growing is two operations, always in this order: `lvextend` then `resize2fs` - or `lvextend -r` which does both. Skip the second and `df` still shows the old size.
- Mount by **UUID** in `/etc/fstab`, never by `/dev/sdb`, because physical device names move between reboots on VMs.
- The VG is the unit of flexibility: add a PV with `vgextend` to grow capacity, and `pvmove` + `vgreduce` + `pvremove` to retire a disk without downtime.
- `/dev/devops-vg/app-data` and `/dev/mapper/devops-vg-app-data` are the same device; the second is the real `dm-N` node the kernel uses.
- Every filesystem must be checked (`e2fsck`) and can only be *shrunk* while unmounted, and xfs cannot be shrunk at all - decide the size before `mkfs`.
- Snapshots are copy-on-write: cheap to create, they only grow as the origin is written to, and `lvconvert --merge` is an irreversible rollback.

### Troubleshooting / Gotchas

- **`pvcreate: cannot initialize physical volume "/dev/sdb1"`** - it found a filesystem/partition/LVM signature. Read the message; if you are certain the disk is empty, use `pvcreate -ff -y -z y`.
- **`mkfs.ext4` was run on `/dev/devops-vg` instead of `/dev/devops-vg/app-data`** - that wipes the **VG metadata** and every LV in it. `vgdisplay` afterwards will report a corrupt VG; recovery is `vgcfgbackup` / `vgcfgrestore`. Always paste the full LV path into `mkfs`.
- **`lvextend` succeeded but `df -h` did not change** - you still need `resize2fs` (ext) or `xfs_growfs` (xfs), or `lvextend -r`.
- **`resize2fs: ... is a mounted xfs filesystem` / `resize2fs: Cannot open device`** - wrong filesystem family. `xfs_growfs /mnt/app-data` is the xfs equivalent and takes the mount point.
- **The server booted into emergency mode after editing `/etc/fstab`** - an fstab typo or a missing UUID. Boot with `systemd.unit=rescue.target`, or from a live session run `mount -o remount,rw /` then comment the line. Test with `mount -a` **before** rebooting, and keep `nofail` on optional mounts.
- **After a reboot the loop-backed VG is missing** - loop devices are not persistent. Re-attach the file (`losetup -fP /tmp/disk1.img`), then `vgchange -ay` and `mount /mnt/app-data`. This is a loop-device limitation, not an LVM bug.
- **`vgremove` says `1 volume(s) in this volume group still active`** - an LV is still mapped. `lvremove` it, then `vgchange -an devops-vg`, then `vgremove`.
- **`lvcreate` says `not enough free space`** - check `vgs` for `VFree`, or use `vgextend` to add a PV first.
- **WSL2 has no `/dev/sdX`** - use the loop-file method only. `pvcreate` on the WSL2 virtual disk breaks Docker Desktop's data.
- **`dd` with `of=/dev/sdX`** destroys that disk. `of=` is the *output*; `if=` is the input. Double-check the two letters before pressing Enter.
- **A 500M LV shows as ~484M in `df`** - normal: ext4 reserves ~5% plus inode/journal overhead. Do not "fix" it.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-14-networking-fundamentals-hands-on-checks"></a>
