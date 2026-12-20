# AGENTS.md — .github/workflows/

Deploys `public/` to GitHub Pages on push to `main`. No other CI exists.

## Guardrails

- Do not add a build/compile/test step — the project deliberately has none (see root `AGENTS.md` "Hard
  constraints").
- Do not change the deployed directory away from `public/` without first updating `../../docs/SPEC.md` §1.
- Repo setting **Settings → Pages → Source** must stay `GitHub Actions` for this workflow to take effect;
  that setting lives on GitHub, not in this file, and isn't something this workflow can change for itself.
