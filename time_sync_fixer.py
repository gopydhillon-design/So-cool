"""Time Sync Fixer
- Simple utility to detect large clock skew and suggest fixes.
- In real deployment, this would call OS-level time sync tools (ntp/chrony) with care.
"""
import time, logging, os

logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(message)s')
logger = logging.getLogger('TimeSync')

def measure_skew(reference_timestamp):
    local = int(time.time())
    skew = local - int(reference_timestamp)
    return skew

def quick_check(reference_timestamp=None):
    # reference_timestamp can be passed (e.g., from a trusted server)
    if reference_timestamp is None:
        # fallback: use nearby Google time API would be used in real env (stub)
        reference_timestamp = int(time.time())
    skew = measure_skew(reference_timestamp)
    logger.info(f'Clock skew detected: {skew} seconds')
    if abs(skew) > 300:
        logger.warning('Large clock skew. Recommend running system time sync (ntp/chrony).')
    else:
        logger.info('Clock skew within acceptable range.')
    return skew

if __name__ == '__main__':
    # Example usage: quick check against current time (stub)
    quick_check()
