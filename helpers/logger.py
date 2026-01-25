import logging
import os

logdir = 'loggs'
os.makedirs(logdir, exist_ok = True)
log_file = os.path.join(logdir, 'session_log.log')

logging.basicConfig(
    level = logging.INFO,
    format = '%(asctime)s | %(name)-20s | %(levelname)-8s | %(message)s',
    datefmt = '%H:%M:%S',
    handlers = [
        logging.FileHandler(log_file, encoding="utf-8", mode='w')
    ]

)