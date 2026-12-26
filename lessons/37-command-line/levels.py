"""The levels of logging. Run: uv run levels.py"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("train")

log.debug("batch 17 has 32 examples")
log.info("epoch 1 loss 0.51")
log.warning("3 records were empty")
log.error("the file is missing")
