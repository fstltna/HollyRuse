#!/bin/sh
# Compile HollyRuse for the snap. Usage: ./build-linux.sh [amd64|arm64]
# Set HOLLYWOOD if Hollywood is not at ../Hollywood
set -e
cd "$(dirname "$0")"
HW="${HOLLYWOOD:-../Hollywood}"
ARCH="${1:-amd64}"
case "$ARCH" in
	amd64) TYPE=linux64 ;;
	arm64) TYPE=linuxarm64 ;;
	*) echo "Unknown architecture: $ARCH"; exit 1 ;;
esac
mkdir -p prebuilt
"$HW" HollyRuse.hws -compile "prebuilt/HollyRuse-$ARCH" -exetype "$TYPE"
chmod +x "prebuilt/HollyRuse-$ARCH"
echo "Built prebuilt/HollyRuse-$ARCH. Now run: snapcraft"
