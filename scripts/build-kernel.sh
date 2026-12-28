#!/usr/bin/env bash
# Reproducible host build for HellFireOS bueller kernel work (v6.6 default).
#
# Modes:
#   baseline     multi_v7_defconfig                       -> zImage
#   bueller      multi_v7 + configs/bueller.config        -> zImage
#   dtb          baseline config                          -> ifc6410 DTB (smoke test)
#   bueller-dtb  bueller config + dts/qcom-apq8064-bueller.dts -> bueller DTB
#   paths        print resolved paths (no build, no download)
# Legacy env TARGET=zImage|dtb still works when no mode is given.
#
# Workspace layouts (auto-detected):
#   permanent: <root>/sources/linux-<ver>/  <root>/downloads/  <root>/builds/<mode>/
#              (used when <root>/sources or <root>/downloads or <root>/builds exists)
#   legacy:    <root>/linux-<ver>/          <root>/linux-<ver>.tar.xz  <root>/build-<mode>/
# Default root: $HELLFIRE_DEV_ROOT, else ~/Development/HellFire if present,
# else /tmp/hellfireos-kernel. An existing verified source tree is reused;
# the tarball is downloaded again only if neither tree nor tarball exists.
#
# Host prerequisites: clang, ld.lld, flex, bison, pkg-config, curl, tar, xz.
# Kernel (zImage) builds additionally need bc(1) and a libcrypto providing
# the ENGINE symbols used by certs/extract-cert (OpenSSL 3.x; on OpenSSL 4
# hosts the script links /usr/lib/libcrypto.so.3 when present -- see
# docs/research/apq8064-mainline-audit.md).
#
# Usage: scripts/build-kernel.sh [workdir] [tag] [mode]
# Env: JOBS (default: nproc), HELLFIRE_DEV_ROOT, BUILD_OUT (override output dir)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TAG="${2:-v6.6}"
MODE="${3:-}"
VERSION="${TAG#v}"
JOBS="${JOBS:-$(nproc)}"

if [ -n "${1:-}" ]; then
    WORKDIR="$1"
elif [ -n "${HELLFIRE_DEV_ROOT:-}" ]; then
    WORKDIR="$HELLFIRE_DEV_ROOT"
elif [ -d "$HOME/Development/HellFire" ]; then
    WORKDIR="$HOME/Development/HellFire"
else
    WORKDIR="/tmp/hellfireos-kernel"
fi

if [ -z "$MODE" ]; then
    case "${TARGET:-zImage}" in
        dtb) MODE=dtb ;;
        *)   MODE=bueller ;;
    esac
fi

# --- layout resolution -------------------------------------------------
if [ -d "$WORKDIR/sources/linux-$VERSION" ] || [ -d "$WORKDIR/sources" ] \
   || [ -d "$WORKDIR/downloads" ] || [ -d "$WORKDIR/builds" ]; then
    LAYOUT=permanent
    SRC="$WORKDIR/sources/linux-$VERSION"
    TARBALL="$WORKDIR/downloads/linux-$VERSION.tar.xz"
    OUT="$WORKDIR/builds/$MODE"
else
    LAYOUT=legacy
    SRC="$WORKDIR/linux-$VERSION"
    TARBALL="$WORKDIR/linux-$VERSION.tar.xz"
    OUT="$WORKDIR/build-$MODE"
fi
OUT="${BUILD_OUT:-$OUT}"
FRAGMENT="$REPO_ROOT/configs/bueller.config"
DTS_SRC="$REPO_ROOT/dts/qcom-apq8064-bueller.dts"

exists() { [ -e "$1" ] && echo exists || echo MISSING; }

if [ "$MODE" = "paths" ]; then
    echo "layout:   $LAYOUT ($WORKDIR)"
    echo "source:   $SRC [$(exists "$SRC")]"
    echo "tarball:  $TARBALL [$(exists "$TARBALL")]"
    echo "output:   $OUT [$(exists "$OUT")]"
    echo "fragment: $FRAGMENT [$(exists "$FRAGMENT")]"
    echo "dts:      $DTS_SRC [$(exists "$DTS_SRC")]"
    exit 0
fi

case "$MODE" in
    baseline|bueller|dtb|bueller-dtb) ;;
    *) echo "error: unknown mode: $MODE (baseline|bueller|dtb|bueller-dtb|paths)" >&2; exit 2 ;;
esac

mkdir -p "$OUT"
for tool in clang ld.lld flex bison curl tar xz pkg-config; do
    command -v "$tool" >/dev/null || { echo "error: missing host tool: $tool" >&2; exit 1; }
done
case "$MODE" in
    baseline|bueller)
        command -v bc >/dev/null || { echo "error: missing host tool: bc (required for kernel builds)" >&2; exit 1; }
        ;;
esac

case "$WORKDIR" in
    "$REPO_ROOT"|"$REPO_ROOT"/*)
        echo "warning: workdir is inside the repository; build outputs under" >&2
        echo "         $OUT are git-ignored -- prefer an outside workdir." >&2
        ;;
esac

if [ ! -d "$SRC" ]; then
    mkdir -p "$(dirname "$SRC")" "$(dirname "$TARBALL")"
    [ -f "$TARBALL" ] || curl -L -o "$TARBALL" \
        "https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-$VERSION.tar.xz"
    # Pin the v6.6 tarball (hash computed from the kernel.org download,
    # 2026-12-28; cross-check against kernel.org sha256sums). Other tags
    # are not hash-pinned by this script.
    if [ "$TAG" = "v6.6" ]; then
        EXPECTED="d926a06c63dd8ac7df3f86ee1ffc2ce2a3b81a2d168484e76b5b389aba8e56d0"
        ACTUAL="$(sha256sum "$TARBALL" | cut -d' ' -f1)"
        [ "$ACTUAL" = "$EXPECTED" ] \
            || { echo "error: tarball SHA-256 mismatch (got $ACTUAL, want $EXPECTED)" >&2; exit 1; }
        echo "tarball SHA-256 verified for $TAG"
    fi
    tar -xf "$TARBALL" -C "$(dirname "$SRC")"
fi

# OpenSSL4 hosts: point extract-cert at libcrypto.so.3 when available.
EXTRA=()
if [ -e /usr/lib/libcrypto.so.3 ] && ! nm -D /usr/lib/libcrypto.so.4 2>/dev/null | grep -q ENGINE_load_builtin_engines; then
    EXTRA=(HOSTLDLIBS_extract-cert=/usr/lib/libcrypto.so.3)
    echo "note: linking certs/extract-cert against libcrypto.so.3 (OpenSSL4 workaround)"
fi

MAKE="make -C $SRC ARCH=arm LLVM=1 O=$OUT"

$MAKE multi_v7_defconfig

case "$MODE" in
    bueller|bueller-dtb)
        [ -f "$FRAGMENT" ] || { echo "error: missing fragment: $FRAGMENT" >&2; exit 1; }
        while IFS= read -r line; do
            case "$line" in
                CONFIG_*=y) "$SRC/scripts/config" --file "$OUT/.config" --enable "${line%%=*}" ;;
                CONFIG_*=m) "$SRC/scripts/config" --file "$OUT/.config" --module "${line%%=*}" ;;
                CONFIG_*=n) "$SRC/scripts/config" --file "$OUT/.config" --disable "${line%%=*}" ;;
            esac
        done < "$FRAGMENT"
        $MAKE olddefconfig
        for sym in CONFIG_CFG80211 CONFIG_ATH6KL CONFIG_ATH6KL_USB CONFIG_ATL1C CONFIG_PCIE_QCOM CONFIG_DRM_MSM; do
            grep -q "^$sym=[ym]" "$OUT/.config" \
                || { echo "error: required symbol not enabled after olddefconfig: $sym" >&2; exit 1; }
        done
        echo "bueller fragment applied and verified: $FRAGMENT"
        ;;
esac

case "$MODE" in
    dtb)
        $MAKE qcom/qcom-apq8064-ifc6410.dtb
        ARTIFACTS=("$OUT/arch/arm/boot/dts/qcom/qcom-apq8064-ifc6410.dtb")
        ;;
    bueller-dtb)
        DTS_DST="$SRC/arch/arm/boot/dts/qcom/qcom-apq8064-bueller.dts"
        cp "$DTS_SRC" "$DTS_DST"
        echo "installed DTS into build tree: $DTS_DST"
        $MAKE qcom/qcom-apq8064-bueller.dtb
        ARTIFACTS=("$OUT/arch/arm/boot/dts/qcom/qcom-apq8064-bueller.dtb")
        ;;
    *)
        $MAKE "${EXTRA[@]}" -j"$JOBS" zImage
        ARTIFACTS=("$OUT/arch/arm/boot/zImage")
        ;;
esac

for f in "${ARTIFACTS[@]}"; do
    [ -f "$f" ] || { echo "error: expected artifact missing: $f" >&2; exit 1; }
    sha256sum "$f"
    ls -l "$f"
done
echo "build OK: mode=$MODE tag=$TAG layout=$LAYOUT out=$OUT"
