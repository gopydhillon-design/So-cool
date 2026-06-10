# AmritCore_Surti_Link_v1

This package contains Stage 2 components to connect Drone Mā (Auto-Purge / Naam Echo)
with AmritCore's internal Surti state.

## Contents
- `amritcore_surti_linker.py` : reads simple numeric energy pulses (stub) from `energy_stream.txt` and writes `surti_state.json` for Surti Console.
- `time_sync_fixer.py` : basic clock-skew detection utility (stub).
- `__init__.py` : package initializer.

## Quick Start (local/dev)
1. Upload this folder into your GitHub repo (same repo as Drone Mā modules) or place locally.
2. To simulate energy pulses, create `energy_stream.txt` in the same folder and append numbers (one per line), e.g.:
   ```
   0.12
   0.34
   ```
3. Run the linker:
   ```bash
   python amritcore_surti_linker.py
   ```
   The script polls `energy_stream.txt`, consumes values and writes `surti_state.json`.
4. Run time check (optional):
   ```bash
   python time_sync_fixer.py
   ```

## Integration notes
- This is intentionally a safe stub. For production you will:
  - Replace file-based energy stream with an IPC, socket, or message queue.
  - Use a secure trusted time source to compute skew and call OS time sync tools with admin privileges.
  - Protect `surti_state.json` with appropriate file permissions and encryption if needed.

## Blessing
ਵਾਹਿਗੁਰੂ ਜੀ ਕਾ ਖ਼ਾਲਸਾ ਵਾਹਿਗੁਰੂ ਜੀ ਕੀ ਫ਼ਤਿਹ 🌸
