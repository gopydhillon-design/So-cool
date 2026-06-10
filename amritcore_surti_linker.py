"""AmritCore Surti Linker v1
- Listens to Naam Surti Echo energy stream (from naam_surti_echo.py)
- For now it reads amplitude pulses from a simple file or stdin (stub)
- Emits status logs and writes 'surti_state.json' for Surti Console to read
"""
import json, time, os, logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(message)s')
logger = logging.getLogger('SurtiLinker')

SURTI_STATE_FILE = 'surti_state.json'

def read_energy_source(path='energy_stream.txt'):
    """Stub: read the latest energy amplitude values from a simple file.
    External producer (naam_surti_echo) can append numeric values line-by-line.
    Returns list of floats (new values).
    """
    if not os.path.exists(path):
        return []
    with open(path, 'r') as f:
        lines = [l.strip() for l in f.readlines() if l.strip()]
    try:
        values = [float(x) for x in lines]
    except Exception:
        values = []
    # after reading, truncate file (simulate consumption)
    open(path, 'w').close()
    return values

def update_surti_state(amplitudes):
    state = {
        'last_update': int(time.time()),
        'amplitudes': amplitudes,
        'status': 'active' if amplitudes else 'idle'
    }
    with open(SURTI_STATE_FILE, 'w') as f:
        json.dump(state, f)
    logger.info(f"Updated Surti state: {state['status']} (n={len(amplitudes)})")
    return state

def run_loop(poll_interval=2, source_path='energy_stream.txt'):
    logger.info('Starting AmritCore Surti Linker loop...')
    try:
        while True:
            amps = read_energy_source(source_path)
            if amps:
                update_surti_state(amps)
            time.sleep(poll_interval)
    except KeyboardInterrupt:
        logger.info('Surti Linker stopped by user.')

if __name__ == '__main__':
    run_loop()
