# Codaq sandbox

Free GitHub Actions sandbox for Codaq (4 vCPU / 16 GB / internet, public repo).

- Workflow: `.github/workflows/sandbox.yml`
- Inputs: `cmd` (base64 bash), `job` (id), `timeout` (seconds)
- State: workspace `state/` is restored from Actions cache (`codaq-state-*`) and saved back after every run
- Output: printed between `CODAQ_OUT_START` / `CODAQ_OUT_END` in the job log
