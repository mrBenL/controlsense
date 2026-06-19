#!/usr/bin/env bash
# preflight.sh - Lacunae ControlSense pre-publication verification gate
#
# Read-only. Makes no changes to the repo, containers, or files.
# Run from the repo root on the WSL host:
#     cd ~/controlsense && bash preflight.sh
#
# Output lines are prefixed PASS / WARN / FAIL / INFO so you can grep them.
# Exit code: 0 if no FAILs, 1 if any FAIL.
#
# Suggested home once you trust it: scripts/preflight.sh (commit it).
# Pure ASCII throughout by design.

set -u

PASS=0; WARN=0; FAILC=0
pass() { PASS=$((PASS+1));  printf 'PASS  %s\n' "$1"; }
warn() { WARN=$((WARN+1));  printf 'WARN  %s\n' "$1"; }
fail() { FAILC=$((FAILC+1)); printf 'FAIL  %s\n' "$1"; }
info() { printf 'INFO  %s\n' "$1"; }
section() { printf '\n== %s ==\n' "$1"; }

if [ ! -d .git ]; then
    echo "Run this from the repo root (no .git directory found here)."
    exit 2
fi

# Pathspec excludes for secret scans: SBOMs are pure checksum noise
# (lesson learned: hex hashes drown out real token-shaped strings).
EXCL=( ':(exclude)*sbom*' ':(exclude)*SBOM*' ':(exclude)*spdx*' ':(exclude)*cyclonedx*' ':(exclude)*.gguf' )

# High-signal credential prefixes only. Deliberately NOT matching bare
# hex runs, since those false-positive on CSS colors and checksums.
SECRET_RE='hf_[A-Za-z0-9]{30,}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9]{32,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----'

# ---------------------------------------------------------------- 1
section "1. Git state (push readiness)"

BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo 'unknown')
HEADSH=$(git rev-parse --short=8 HEAD 2>/dev/null || echo 'unknown')
info "branch=$BRANCH  head=$HEADSH"

DIRTY=$(git status --porcelain | wc -l)
if [ "$DIRTY" -eq 0 ]; then
    pass "working tree clean"
else
    warn "working tree has $DIRTY uncommitted/untracked change(s); commit or stash before tagging a release"
fi

if git remote get-url origin >/dev/null 2>&1; then
    info "origin = $(git remote get-url origin)"
    if command -v timeout >/dev/null 2>&1; then
        timeout 15 git fetch -q origin 2>/dev/null || info "could not fetch origin (offline?); ahead/behind may be stale"
    else
        git fetch -q origin 2>/dev/null || info "could not fetch origin (offline?); ahead/behind may be stale"
    fi
    if git rev-parse --verify -q "origin/$BRANCH" >/dev/null 2>&1; then
        AHEAD=$(git rev-list --count "origin/$BRANCH..HEAD")
        BEHIND=$(git rev-list --count "HEAD..origin/$BRANCH")
        if [ "$AHEAD" -gt 0 ]; then
            warn "$AHEAD commit(s) not yet pushed to origin/$BRANCH"
        else
            pass "no unpushed commits vs origin/$BRANCH"
        fi
        if [ "$BEHIND" -gt 0 ]; then
            warn "local branch is behind origin/$BRANCH by $BEHIND commit(s)"
        fi
    else
        warn "origin has no branch '$BRANCH' yet (first push still pending)"
    fi
else
    warn "no 'origin' remote configured; add it before publishing (git remote add origin ...)"
fi

# ---------------------------------------------------------------- 2
section "2. Secrets: working tree, tracked files, full history"

if [ -f .env ]; then
    info ".env exists in working tree (fine if ignored and any exposed token was rotated)"
fi

if git check-ignore -q .env 2>/dev/null; then
    pass ".env is covered by .gitignore"
else
    fail ".env is NOT gitignored; add it before any push"
fi

if git ls-files --error-unmatch .env >/dev/null 2>&1; then
    fail ".env is currently TRACKED by git; untrack it (git rm --cached .env) before pushing"
else
    pass ".env is not tracked"
fi

ENVHIST=$(git log --all --oneline -- .env '.env.*' ':(exclude).env.example' 2>/dev/null | wc -l)
if [ "$ENVHIST" -eq 0 ]; then
    pass "no .env file ever committed in history"
else
    fail ".env appears in $ENVHIST historical commit(s); history rewrite needed before a public push"
fi

TRACKED_HITS=$(git grep -IE "$SECRET_RE" -- "${EXCL[@]}" 2>/dev/null | wc -l)
if [ "$TRACKED_HITS" -eq 0 ]; then
    pass "no credential-shaped strings in tracked files (SBOMs excluded from scan)"
else
    fail "$TRACKED_HITS credential-shaped line(s) in tracked files; inspect: git grep -nIE '<pattern>'"
fi

HIST_HITS=$(git log -p --all -- . "${EXCL[@]}" 2>/dev/null | grep -acE "$SECRET_RE")
if [ "$HIST_HITS" -eq 0 ]; then
    pass "no credential-shaped strings anywhere in git history (SBOMs excluded)"
else
    fail "$HIST_HITS credential-shaped line(s) in git HISTORY; do not push until investigated (gitleaks or git log -p)"
fi

info "NOT verifiable locally: that the previously exposed HF token was actually revoked at huggingface.co/settings/tokens"

# ---------------------------------------------------------------- 3
section "3. Repo hygiene"

ZTRACK=$(git ls-files | grep -c 'Zone.Identifier' || true)
if [ "$ZTRACK" -eq 0 ]; then
    pass "no Zone.Identifier files tracked"
else
    fail "$ZTRACK Zone.Identifier file(s) tracked; remove before push"
fi

ZTREE=$(find . -name '*Zone.Identifier*' -not -path './.venv/*' -not -path './.git/*' 2>/dev/null | wc -l)
if [ "$ZTREE" -gt 0 ]; then
    warn "$ZTREE Zone.Identifier file(s) in working tree (untracked is OK, but tidy them)"
fi

if git check-ignore -q .venv 2>/dev/null; then
    pass ".venv is gitignored"
else
    warn ".venv not matched by .gitignore rules"
fi

if git check-ignore -q models/lacunae-controlsense-q8.gguf 2>/dev/null; then
    pass "model weights path (models/*.gguf) is gitignored"
else
    warn "models/lacunae-controlsense-q8.gguf is not ignored; confirm weights cannot be committed"
fi

BIGFILES=$(git ls-files -z | xargs -0 -r stat -c '%s %n' 2>/dev/null | awk '$1>52428800 {print $2 " (" int($1/1048576) " MB)"}')
if [ -z "$BIGFILES" ]; then
    pass "no tracked file exceeds 50 MB"
else
    fail "tracked file(s) over 50 MB: $BIGFILES"
fi

SBOMS=$(git ls-files | grep -icE 'sbom|spdx|cyclonedx|cdx' || true)
if [ "$SBOMS" -gt 0 ]; then
    pass "SBOM file(s) tracked in repo ($SBOMS match(es))"
else
    warn "no SBOM files found among tracked files; expected CycloneDX + SPDX"
fi

GAPCSV=$(git ls-files gap_registers 2>/dev/null | wc -l)
if [ "$GAPCSV" -eq 0 ]; then
    pass "no gap register CSVs tracked (scan outputs stay local)"
else
    warn "$GAPCSV file(s) tracked under gap_registers/; confirm none derive from real org policies before publishing"
fi

# ---------------------------------------------------------------- 4
section "4. Adapter directory (HuggingFace upload safety)"

ADAPTER_DIR=$(find models -maxdepth 2 -type d -name '*adapter*' 2>/dev/null | head -1)
if [ -z "$ADAPTER_DIR" ]; then
    warn "no adapter directory found under models/; locate it manually before the HF upload"
else
    info "adapter dir: $ADAPTER_DIR -- contents:"
    ls -la "$ADAPTER_DIR" | sed 's/^/      /'

    CKPTS=$(find "$ADAPTER_DIR" -maxdepth 1 -type d -name 'checkpoint-*' 2>/dev/null | wc -l)
    if [ "$CKPTS" -eq 0 ]; then
        pass "no checkpoint-* training directories present"
    else
        fail "$CKPTS checkpoint-* dir(s) present (e.g. checkpoint-50/63); these contain optimizer pickles and MUST NOT ship"
    fi

    PICKLES=$(find "$ADAPTER_DIR" -type f \( -name '*.bin' -o -name '*.pt' -o -name '*.pth' -o -name '*.pkl' \) 2>/dev/null)
    if [ -z "$PICKLES" ]; then
        pass "no pickle-format files (.bin/.pt/.pth/.pkl) in adapter dir"
    else
        warn "pickle-format file(s) found; ship safetensors only:"
        echo "$PICKLES" | sed 's/^/      /'
    fi

    if [ -f "$ADAPTER_DIR/adapter_model.safetensors" ]; then
        pass "adapter_model.safetensors present"
    else
        warn "adapter_model.safetensors not found at top level of adapter dir"
    fi
    if [ -f "$ADAPTER_DIR/adapter_config.json" ]; then
        pass "adapter_config.json present"
    else
        warn "adapter_config.json not found; HF repo needs it for PEFT loading"
    fi
fi

# ---------------------------------------------------------------- 5
section "5. Privacy posture: offline mode, telemetry, port exposure"

CF=""
for f in docker-compose.yml docker-compose.yaml compose.yml compose.yaml; do
    if [ -f "$f" ]; then CF="$f"; break; fi
done

if grep -rqs 'HF_HUB_OFFLINE' $CF Dockerfile 2>/dev/null && grep -rqs 'TRANSFORMERS_OFFLINE' $CF Dockerfile 2>/dev/null; then
    pass "HF_HUB_OFFLINE and TRANSFORMERS_OFFLINE are set in container config"
else
    fail "offline env vars not found in compose/Dockerfile; sentence-transformers will still phone home to huggingface.co on startup"
fi

CLAIMS=$(grep -rinsE 'air.?gap|fully (local|offline)|no data (ever )?leaves|never leaves' README.md SECURITY.md docs 2>/dev/null | wc -l)
if [ "$CLAIMS" -gt 0 ]; then
    info "$CLAIMS airgap/fully-local claim line(s) in docs; valid only if the offline vars above PASS and an egress-blocked test confirms"
fi

if grep -rqsE 'analytics_enabled|GRADIO_ANALYTICS_ENABLED' $CF Dockerfile app.py 2>/dev/null; then
    pass "Gradio analytics flag is explicitly set"
else
    warn "Gradio analytics not explicitly disabled; set GRADIO_ANALYTICS_ENABLED=False (env) or analytics_enabled=False"
fi

if grep -rqsE 'ANONYMIZED_TELEMETRY|anonymized_telemetry' $CF Dockerfile app.py rag 2>/dev/null; then
    pass "ChromaDB telemetry flag is explicitly set"
else
    warn "ChromaDB telemetry not explicitly disabled; set ANONYMIZED_TELEMETRY=False or Settings(anonymized_telemetry=False)"
fi

SHARES=$(grep -rn 'share=True' --include='*.py' . 2>/dev/null | grep -v '.venv' | wc -l)
if [ "$SHARES" -eq 0 ]; then
    pass "no gradio share=True anywhere (no public tunnel)"
else
    fail "share=True found in code; this opens a public gradio.live tunnel"
fi

if [ -n "$CF" ]; then
    if grep -qE '127\.0\.0\.1:7860' "$CF"; then
        pass "UI port 7860 is published on loopback only"
    elif grep -qE '7860:7860' "$CF"; then
        warn "port mapping '7860:7860' binds all host interfaces (LAN-exposed); recommend '127.0.0.1:7860:7860' given the accepted Gradio SSRF CVE"
    else
        info "no 7860 mapping found in $CF; check how the UI is exposed"
    fi
    if grep -qE '11434:11434' "$CF"; then
        warn "Ollama port 11434 is published to the host; only the app container needs it, so drop the mapping and keep it network-internal"
    else
        pass "Ollama port 11434 not published to host"
    fi
else
    warn "no docker compose file found in repo root"
fi

if [ -f .dockerignore ]; then
    for entry in .env .venv models gap_registers; do
        if grep -qE "^${entry}" .dockerignore 2>/dev/null; then
            pass ".dockerignore excludes ${entry}"
        else
            warn ".dockerignore missing '${entry}'; risk of baking it into the image build context"
        fi
    done
else
    warn "no .dockerignore; .env and model weights can leak into image layers via build context"
fi

# ---------------------------------------------------------------- 6
section "6. Static analysis (Bandit) and suppressions"

if command -v bandit >/dev/null 2>&1; then
    BJSON=$(bandit -r . -x ./.venv,./.git,./models,./data,./gap_registers -f json 2>/dev/null)
    BH=$(printf '%s' "$BJSON" | grep -c '"issue_severity": "HIGH"' || true)
    BM=$(printf '%s' "$BJSON" | grep -c '"issue_severity": "MEDIUM"' || true)
    BL=$(printf '%s' "$BJSON" | grep -c '"issue_severity": "LOW"' || true)
    info "bandit findings: High=$BH Medium=$BM Low=$BL (baseline: 0/0/5)"
    if [ "$BH" -eq 0 ] && [ "$BM" -eq 0 ]; then
        pass "bandit clean at High/Medium severity"
    else
        fail "bandit reports High=$BH Medium=$BM; investigate before publishing"
    fi
else
    warn "bandit not on PATH in this shell; activate .venv and re-run, or: pip install bandit"
fi

NOSEC=$(grep -rE '#[[:space:]]*nosec' --include='*.py' . 2>/dev/null | grep -v '.venv' | wc -l)
info "nosec suppressions in code: $NOSEC (baseline: 3; each one should have a justification comment)"

# ---------------------------------------------------------------- 7
section "7. Documentation reality checks"

LIC=$(ls LICENSE* 2>/dev/null | head -1)
if [ -n "$LIC" ] && grep -qi 'PolyForm Noncommercial' "$LIC"; then
    pass "license file present and is PolyForm Noncommercial"
else
    warn "LICENSE missing or does not reference PolyForm Noncommercial 1.0.0"
fi
if grep -rqs 'support@benluthy.com' README.md "$LIC" 2>/dev/null; then
    pass "commercial-licensing contact present"
else
    warn "support@benluthy.com not found in README/LICENSE; add the commercial routing line"
fi

if [ -f README.md ]; then
    if grep -qi 'nvidia container toolkit' README.md; then
        pass "README mentions NVIDIA Container Toolkit"
    else
        warn "README friction edit pending: NVIDIA Container Toolkit prerequisite not mentioned"
    fi
    if grep -qiE '[0-9]+[[:space:]]*GB' README.md; then
        pass "README states a disk-space figure"
    else
        warn "README friction edit pending: no disk-space requirement (~25 GB) stated"
    fi
    if grep -qiE 'hf[ _-]?token|huggingface.{0,30}token|license acceptance' README.md; then
        pass "README covers HF token / license acceptance steps"
    else
        warn "README friction edit pending: HF token / license acceptance steps not found"
    fi
else
    fail "README.md not found"
fi

if [ -f SECURITY.md ]; then
    if grep -qiE 'ssrf|cve' SECURITY.md; then
        pass "SECURITY.md documents the CVE/SSRF risk acceptance"
    else
        warn "SECURITY.md does not mention the accepted Gradio SSRF CVE; document it"
    fi
else
    warn "SECURITY.md not found"
fi

GRADIO_PIN=$(grep -iE '^gradio' requirements.txt 2>/dev/null | head -1)
if [ -n "$GRADIO_PIN" ]; then
    info "requirements pin: $GRADIO_PIN (SSRF fix lands in gradio 6.6.0+; acceptable for local-only IF port 7860 is loopback-bound)"
else
    warn "no gradio pin found in requirements.txt"
fi

# ---------------------------------------------------------------- 8
section "8. Eval harness wiring"

EVAL_FILE=$(find . -maxdepth 3 -name 'score_evals.py' -not -path './.venv/*' 2>/dev/null | head -1)
if [ -z "$EVAL_FILE" ]; then
    warn "run_evals.py not found; eval harness location unknown"
else
    CALLS=$(grep -nE 'score_single\(' "$EVAL_FILE" | grep -cv 'def score_single' || true)
    if [ "$CALLS" -gt 0 ]; then
        pass "score_single() is invoked in $EVAL_FILE ($CALLS call site(s)); run it and record the measured figure"
    else
        warn "score_single() defined but never called in $EVAL_FILE; either wire it before launch or keep the explicit no-measured-accuracy disclaimer in the model card"
    fi
fi

# ---------------------------------------------------------------- 9
section "9. Manual items this script cannot check"

cat <<'MANUAL'
  [ ] Confirm the previously exposed HF token shows REVOKED at huggingface.co/settings/tokens
  [ ] Enable GitHub secret scanning + push protection + Dependabot alerts BEFORE flipping the repo public
  [ ] Push commits, flip repo public, tag v1.0.0, attach SBOMs to the GitHub Release
  [ ] Upload adapter to HF (MrBenL/controlsense), set public, fill model card metadata
      (base_model, explicit adapter license, tags; keep the no-measured-accuracy wording honest)
  [ ] Clean-clone end-to-end build on the ThinkBox: git clone -> docker compose up -> scan a policy
  [ ] Airgap proof: after first model pull, block egress (firewall rule) and confirm the stack still runs
  [ ] Launch post (LinkedIn + benluthy.com)
MANUAL

# ---------------------------------------------------------------- summary
section "Summary"
printf 'PASS=%d  WARN=%d  FAIL=%d\n' "$PASS" "$WARN" "$FAILC"
if [ "$FAILC" -gt 0 ]; then
    echo "Result: NOT ready to publish. Resolve FAIL items first."
    exit 1
else
    echo "Result: no blocking failures. Review WARN items, then work the manual list."
    exit 0
fi
