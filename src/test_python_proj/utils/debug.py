import sys

class Debug__:

    is_debug = True
    is_show = False

    CEND = '\033[0m'
    CBOLD = '\033[1m'
    CRED = '\033[91m'
    CGREEN = '\033[32m'
    CYELLOW = '\033[33m'
    CBLUE = '\033[34m'
    CVIOLET = '\033[35m'
    CBEIGE = '\033[36m'

    @staticmethod
    def show(intro, df, nb_lines=20, concat_detail=True, color=None):
        if not Debug__.is_debug:
            return
        if not Debug__.is_show:
            return

        if color is None:
            color = Debug__.CBEIGE
        try:
            print(color + intro)
            if df is None:
                print('+----------+')
                print('!   None   !')
                print('+----------+')
            else:
                df.show(nb_lines, concat_detail)
        except Exception as e:
            sys.stdout.write(Debug__.CEND)
            print(e)
        finally:
            sys.stdout.write(Debug__.CEND)

    @staticmethod
    def print(text, color=None):
        if not Debug__.is_debug:
            return

        if color is None:
            color = Debug__.CBEIGE
        sys.stdout.write(color)
        print(text)
        sys.stdout.write(Debug__.CEND)
