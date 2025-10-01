import logging
import sys

from utils import Debug__


class Logger:
    class __Logger:
        def __init__(self):
            logging.config.fileConfig('/test_python_proj/config/log4j.properties')
            self.logger = logging.getLogger('root')

        def error(self, text, args=None, kwargs=None):
            print('\033[91m')
            if kwargs is not None:
                if args is not None:
                    self.logger.error(text, args, kwargs)
                else:
                    self.logger.error(text, args)
            else:
                self.logger.error(text)
            print('\033[0m')

        def warning(self, text, args=None, kwargs=None):
            sys.stdout.write('\033[93m')
            if kwargs is not None:
                if args is not None:
                    self.logger.warning(text, args, kwargs)
                else:
                    self.logger.warning(text, args)
            else:
                self.logger.warning(text)
            sys.stdout.write('\033[0m')

        def info(self, text, args=None, kwargs=None):
            sys.stdout.write('\033[92m')
            if kwargs is not None:
                if args is not None:
                    self.logger.info(text, args, kwargs)
                else:
                    self.logger.info(text, args)
            else:
                self.logger.info(text)
            sys.stdout.write('\033[0m')

        def debug(self, text, args=None, kwargs=None):
            sys.stdout.write('\033[32m')
            if kwargs is not None:
                if args is not None:
                    self.logger.debug(text, args, kwargs)
                else:
                    self.logger.debug(text, args)
            else:
                self.logger.debug(text)
            sys.stdout.write('\033[0m')

    logger_instance = None

    @staticmethod
    def get_instance():
        if not Logger.logger_instance:
            Logger.logger_instance = Logger.__Logger()

        if Debug__.is_debug:
            return Logger.logger_instance
        else:
            return Logger.logger_instance.logger
