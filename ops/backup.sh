#!/usr/bin/env bash
set -euo pipefail
umask 077
dest=".runtime/${STACK:-demo}/backup-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$dest"
for service in hiring support; do
  ./stack exec -T "$service-db" pg_dump -U postgres -Fc postgres >"$dest/$service.dump"
  ./stack exec -T "$service-db" pg_restore --list <"$dest/$service.dump" >"$dest/$service.contents"
done
./stack images >"$dest/images.txt"
echo "$dest"
