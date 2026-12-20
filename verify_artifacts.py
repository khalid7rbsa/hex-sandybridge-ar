"""Verify Hex PE artifacts (read-only).

Usage: python verify_artifacts.py <hex.exe> [hex.com] ...

Checks every file is a valid x86-64 PE image, that hex.exe imports no
vulkan DLL, and prints size and SHA-256. Installer executables are 32-bit
Inno Setup engines by design, so only files named hex*.exe/hex*.com are
required to be x64.
"""

import hashlib
import struct
import sys
from pathlib import Path

PE32_MAGIC = 0x10B
PE32_PLUS_MAGIC = 0x20B
MACHINE_X64 = 0x8664


def read_pe(path: Path):
    data = path.read_bytes()
    if data[:2] != b"MZ":
        raise SystemExit(f"{path}: not an MZ executable")
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe_off:pe_off + 4] != b"PE\0\0":
        raise SystemExit(f"{path}: missing PE signature")
    machine = struct.unpack_from("<H", data, pe_off + 4)[0]
    nsections = struct.unpack_from("<H", data, pe_off + 6)[0]
    opt_off = pe_off + 24
    magic = struct.unpack_from("<H", data, opt_off)[0]
    if magic not in (PE32_MAGIC, PE32_PLUS_MAGIC):
        raise SystemExit(f"{path}: unknown optional header magic {magic:#x}")
    subsystem = struct.unpack_from("<H", data, opt_off + 68)[0]
    return data, machine, nsections, magic, subsystem, pe_off, opt_off


def imports(data: bytes, pe_off: int, opt_off: int):
    magic = struct.unpack_from("<H", data, opt_off)[0]
    dd_off = opt_off + (96 if magic == PE32_MAGIC else 112)
    import_rva = struct.unpack_from("<I", data, dd_off + 8)[0]
    if not import_rva:
        return
    nsec = struct.unpack_from("<H", data, pe_off + 6)[0]
    sec_off = opt_off + struct.unpack_from("<H", data, pe_off + 20)[0]
    sections = []
    for i in range(nsec):
        s = sec_off + i * 40
        vsize, vaddr, rawsize, rawptr = struct.unpack_from("<IIII", data, s + 8)
        sections.append((vaddr, max(vsize, rawsize), rawptr))

    def rva_to_off(rva):
        for vaddr, size, rawptr in sections:
            if vaddr <= rva < vaddr + size:
                return rawptr + (rva - vaddr)
        raise ValueError(f"RVA {rva:#x} outside sections")

    off = rva_to_off(import_rva)
    while True:
        desc = data[off:off + 20]
        if len(desc) < 20 or desc == b"\0" * 20:
            break
        name_rva = struct.unpack_from("<I", desc, 12)[0]
        if name_rva:
            name_off = rva_to_off(name_rva)
            end = data.index(b"\0", name_off)
            yield data[name_off:end].decode("ascii", "replace").lower()
        off += 20


def report(path: Path, require_x64: bool):
    data, machine, nsections, magic, subsystem, pe_off, opt_off = read_pe(path)
    kind = "PE32+" if magic == PE32_PLUS_MAGIC else "PE32"
    arch = {MACHINE_X64: "x64", 0x14C: "x86", 0xAA64: "arm64"}.get(machine, hex(machine))
    print(f"{path.name}: {len(data)} bytes, {arch}, {kind}, {nsections} sections, subsystem={subsystem}")
    print(f"  sha256 {hashlib.sha256(data).hexdigest()}")
    if require_x64 and machine != MACHINE_X64:
        raise SystemExit(f"{path}: expected x86-64, got {arch}")
    return data, pe_off, opt_off


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    for arg in argv[1:]:
        path = Path(arg)
        require_x64 = path.name.lower() in ("hex.exe", "hex.com")
        if require_x64:
            data, pe_off, opt_off = report(path, True)
            dlls = sorted(set(imports(data, pe_off, opt_off)))
            vulkan = [d for d in dlls if d.startswith("vulkan")]
            print(f"  imports {len(dlls)} DLLs")
            if vulkan:
                raise SystemExit(f"{path.name} imports {vulkan}; Vulkan was meant to be skipped")
            print("  no Vulkan import")
        else:
            report(path, False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
